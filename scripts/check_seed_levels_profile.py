# /// script
# requires-python = ">=3.12"
# dependencies = ["rdflib==7.1.4", "pyshacl==0.30.1"]
# ///
"""Offline acceptance and refusal controls for the opt-in work levels."""
from pathlib import Path

from pyshacl import validate
from rdflib import DCTERMS, RDF, SH, Graph, Literal, Namespace, URIRef

PROFILE = Path(__file__).resolve().parents[1] / "profiles/seed-levels"
SHAPES = Graph().parse(PROFILE / "shapes.ttl")
Q = Namespace("https://w3id.org/intigraph/quechua/ns#")
SCHEMA = Namespace("https://schema.org/")
EX = Namespace("https://example.org/work/")


def example():
    return Graph().parse(PROFILE / "example.ttl")


def check(data, name, missing=None):
    conforms, results, report = validate(data, shacl_graph=SHAPES, inference="none")
    messages = [str(m).lower() for m in results.objects(None, SH.resultMessage)]
    if missing is None:
        if not conforms:
            raise AssertionError(f"{name}: expected acceptance\n{report}")
    elif conforms or not any(missing in m for m in messages):
        raise AssertionError(f"{name}: expected refusal naming {missing}\n{report}")
    print(f"PASS {name}")


def main():
    targets = set(SHAPES.objects(None, SH.targetSubjectsOf))
    if targets != {Q.workLevel} or any(SHAPES.triples((None, SH.targetClass, None))):
        raise AssertionError("Only subjects of workLevel should be targeted")

    check(example(), "all levels and two orders including review with zero paths")
    task = example()
    task.remove((EX.task, Q.check, None))
    check(task, "task action without check", "check")
    task.remove((EX.task, Q.workLevel, None))
    check(task, "same action without level")

    legacy = Graph()
    legacy.add((EX.issue, RDF.type, SCHEMA.Action))
    legacy.add((EX.issue, SCHEMA.identifier, Literal("42")))
    legacy.add((EX.issue, SCHEMA.name, Literal("Repair index")))
    legacy.add((EX.issue, SCHEMA.description, Literal("Add the appendix.")))
    check(legacy, "existing action without level")
    legacy.add((EX.issue, Q.level, Literal("MUST")))
    legacy.add((EX.issue, Q.jobOrder, EX.unfinished))
    check(legacy, "unrelated obligation level and unselected order")

    for subject, field, message in [
        (EX.epic, Q.outcome, "outcome"),
        (EX.epic, Q.doneWhen, "done-when"),
        (EX.design, DCTERMS.references, "decision"),
        (EX.spec, Q.hasRequirement, "requirement"),
        (EX.back, SCHEMA.text, "text"),
        (EX.back, Q.check, "check"),
        (EX.task, Q.goal, "goal"),
        (EX.task, Q.before, "before"),
        (EX.task, Q.doneAt, "done-at"),
        (EX.task, Q.satisfies, "requirement"),
        (EX.review, Q.endsWith, "ends-with"),
    ]:
        data = example()
        data.remove((subject, field, None))
        check(data, f"{subject} missing {message}", message)

    standalone = example()
    standalone.remove((EX.task, Q.satisfies, None))
    standalone.remove((EX.task, RDF.type, None))
    standalone.add((EX.task, Q.requirementText, Literal("List all five chapters.")))
    standalone.set((EX.task, Q.doneAt, Literal("merge")))
    check(standalone, "inline requirement without item type")
    standalone.set((EX.task, Q.check, Literal("  ")))
    check(standalone, "blank check without item type", "check")

    for subject, field, value, message in [
        (EX.task, Q.workLevel, "bug", "work level"),
        (EX.task, Q.doneAt, "report", "done-at"),
        (EX.review, Q.endsWith, "install", "ends-with"),
        (EX.review, Q.expectedPath, EX.path, "expected path"),
        (EX.edit, Q.givenFact, 42, "given fact"),
        (EX.edit, Q.mustNot, "", "must-not"),
        (EX.edit, DCTERMS.requires, "spec", "must-read"),
        (EX.edit, DCTERMS.references, EX.spec, "decided"),
    ]:
        data = example()
        data.set((subject, field, value if isinstance(value, URIRef) else Literal(value)))
        check(data, f"invalid {message}", message)

    data = example()
    data.add((EX.task, Q.workLevel, Literal("design")))
    check(data, "multiple work levels", "work level")


if __name__ == "__main__":
    main()
