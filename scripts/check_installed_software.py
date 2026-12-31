# /// script
# requires-python = ">=3.12"
# dependencies = ["rdflib==7.1.4", "pyshacl==0.30.1"]
# ///
"""Check the installed software profile against its examples and recorded cases."""
import json
import re
import shutil
import tempfile
from pathlib import Path

from pyshacl import validate
from rdflib import Graph, Literal, Namespace, RDF, RDFS, SH, URIRef

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "profiles/installed-software"
Q = Namespace("https://w3id.org/intigraph/quechua/ns#")
QP = Namespace("https://w3id.org/intigraph/quipu/ns#")
EX = Namespace("https://example.org/inventory/")
OLDER = "scbrown.github.io"
CASES = (26, 24)  # conforming, rejected


def check_address(profile):
    """Refuse the older address, except where a README sentence explains it."""
    for path in sorted(p for p in profile.rglob("*") if p.is_file()):
        text = path.read_text()
        if path == profile / "README.md":
            sentences = re.split(r"(?<=[.!?])\s+|\n\s*\n|\n(?=[|#])", text)
            text = "\n".join(s for s in sentences if "older address" not in " ".join(s.split()))
        if OLDER in text:
            raise ValueError(f"{path.relative_to(profile)} contains the older address {OLDER}")


def check_address_controls():
    """One bad line in any profile file, the README included, must be refused."""
    check_address(PROFILE)
    names = sorted(str(p.relative_to(PROFILE)) for p in PROFILE.rglob("*") if p.is_file())
    for name in names:
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "profile"
            shutil.copytree(PROFILE, copy)
            with (copy / name).open("a") as handle:
                handle.write(f"\n<https://{OLDER}/quechua/ns#StackMember> .\n")
            try:
                check_address(copy)
            except ValueError as error:
                assert name in str(error), error
            else:
                raise AssertionError(f"older address accepted in {name}")
    print(f"Older address absent; one bad line refused in each of {len(names)} files")


def check_examples(shapes, mapping):
    catalog = Graph().parse(ROOT / "ns-stable.ttl")
    vocabulary = Graph().parse(PROFILE / "vocabulary.ttl")
    assert not vocabulary - catalog
    assert not list(vocabulary.triples((None, RDFS.domain, None)))
    for graph in (vocabulary, catalog):
        assert not list(graph.objects(Q.installHost, RDFS.range))
    targets = set(vocabulary.subjects()) | set(shapes.subjects(RDF.type, SH.NodeShape))
    targets.update((Q.sourceKind, Q.InstallStateFluent, URIRef("https://schema.org/softwareVersion")))
    assert set(mapping.values()) == targets and len(mapping) == len(targets)
    assert set(shapes.predicate_objects(Q.InstallStateFluent)) == {
        (SH.path, Q.installState), (SH.targetClass, Q.HostProgramPair),
        (QP.currentValuePolicy, Literal("latest")),
    }
    good = Graph().parse(PROFILE / "good.ttl")
    ok, _, message = validate(good, shacl_graph=shapes)
    assert ok, message
    bad = Graph().parse(PROFILE / "bad.ttl")
    ok, report, message = validate(bad, shacl_graph=shapes)
    assert not ok and set(report.objects(None, SH.focusNode)) == {
        EX.empty, EX.missing, EX.first, EX.other,
    }, message
    assert set(report.objects(None, SH.sourceConstraintComponent)) == {SH.OrConstraintComponent}
    print("Inventory catalog, map targets, fluent and both branches of each alternative verified")


def check_cases(folder, shapes):
    """Every recorded case must be present, unchanged and give its recorded verdict."""
    expected = json.loads((folder / "expected.json").read_text())
    present = {str(p.relative_to(folder)) for p in folder.rglob("*") if p.is_file()} - {"expected.json"}
    recorded = {f"{name}.ttl" for name in expected}
    recorded |= {f"originals/{case['from']}.ttl" for case in expected.values()}
    if recorded - present:
        raise ValueError(f"missing case {sorted(recorded - present)}")
    if present - recorded:
        raise ValueError(f"extra case {sorted(present - recorded)}")
    verdicts = [case["conforms"] for case in expected.values()]
    counts = (verdicts.count(True), verdicts.count(False))
    if counts != CASES or len(verdicts) != sum(CASES):
        raise ValueError(f"expected {CASES} conforming and rejected cases, found {counts}")
    for name, case in expected.items():
        data = Graph().parse(folder / f"{name}.ttl")
        original = set(Graph().parse(folder / f"originals/{case['from']}.ttl"))
        removed, added = (set(Graph().parse(data="\n".join(case[key]), format="nt")) for key in ("removed", "added"))
        if not removed <= original or set(data) != (original - removed) | added:
            raise ValueError(f"changed case {name}")
        actual, _, message = validate(data, shacl_graph=Graph() + shapes)
        if actual is not case["conforms"]:
            raise ValueError(f"wrong verdict for {name}: {message}")


def check_case_controls(shapes):
    """A missing, extra or changed case and a wrong verdict must each be refused."""
    source = PROFILE / "fixtures"
    check_cases(source, shapes)
    good, bad = "no-role-good", "no-role-bad"

    def edit_index(folder, change):
        path = folder / "expected.json"
        index = json.loads(path.read_text())
        change(index)
        path.write_text(json.dumps(index))

    def missing(folder):
        (folder / f"{bad}.ttl").unlink()

    def dropped(folder):
        missing(folder)
        edit_index(folder, lambda index: index.pop(bad))

    def extra(folder):
        shutil.copy(folder / f"{bad}.ttl", folder / "unrecorded.ttl")

    def changed(folder):
        path = folder / f"{bad}.ttl"
        text = path.read_text()
        assert '"1.9.0"' in text
        path.write_text(text.replace('"1.9.0"', '"1.9.1"'))

    def swapped(folder):
        # Swapping two verdicts keeps the totals, so only validation can notice.
        edit_index(folder, lambda index: (
            index[good].update(conforms=False), index[bad].update(conforms=True)))

    controls = (
        (missing, "missing case"), (dropped, "conforming and rejected cases"),
        (extra, "extra case"), (changed, f"changed case {bad}"), (swapped, "wrong verdict for no-role"),
    )
    for damage, reason in controls:
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "fixtures"
            shutil.copytree(source, copy)
            damage(copy)
            try:
                check_cases(copy, shapes)
            except ValueError as error:
                assert reason in str(error), error
            else:
                raise AssertionError(f"{damage.__name__} control accepted")
    print(f"{CASES[0]} conforming and {CASES[1]} rejected cases verified; "
          f"{len(controls)} damaged copies refused")


if __name__ == "__main__":
    shapes = Graph().parse(PROFILE / "shapes.ttl")
    names = json.loads((PROFILE / "iri-map.json").read_text())
    mapping = {URIRef(old): URIRef(new) for old, new in names.items()}
    # Keep the comparison graph pristine when pySHACL expands its input.
    check_examples(Graph() + shapes, mapping)
    check_address_controls()
    check_case_controls(shapes)
