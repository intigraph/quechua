# /// script
# requires-python = ">=3.12"
# dependencies = ["rdflib==7.1.4", "pyshacl==0.30.1"]
# ///
"""Check local inventory examples and optionally replay a trusted source suite."""
import argparse
import json
import runpy
import unittest
from collections import Counter
from pathlib import Path

from pyshacl import validate
from rdflib import Graph, Literal, Namespace, RDF, RDFS, SH, URIRef
from rdflib.compare import isomorphic

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "profiles/installed-software"
Q = Namespace("https://w3id.org/intigraph/quechua/ns#")
QP = Namespace("https://w3id.org/intigraph/quipu/ns#")
EX = Namespace("https://example.org/inventory/")


def check_examples(shapes, mapping):
    catalog = Graph().parse(ROOT / "ns-stable.ttl")
    vocabulary = Graph().parse(PROFILE / "vocabulary.ttl")
    assert not vocabulary - catalog
    assert not list(vocabulary.triples((None, RDFS.domain, None)))
    targets = set(vocabulary.subjects()) | set(shapes.subjects(RDF.type, SH.NodeShape))
    targets.update((Q.sourceKind, Q.InstallStateFluent, URIRef("https://schema.org/softwareVersion")))
    assert set(mapping.values()) == targets and len(mapping) == len(targets)
    assert set(shapes.predicate_objects(Q.InstallStateFluent)) == {
        (SH.path, Q.installState), (SH.targetClass, Q.InstallationTarget),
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


def replay(source, shapes, mapping):
    suite = runpy.run_path(str(source / "tests/test_stack_inventory.py"))
    original = Graph().parse(source / "shapes/stack-inventory.shapes.ttl")

    def translate(graph):
        result = Graph()
        for triple in graph:
            result.add(tuple(mapping.get(term, term) for term in triple))
        return result

    # The host appears solely in a range declaration, outside the rules.
    assert (Q.installHost, RDFS.range, Q.InstallationHost) in translate(original)
    # Exclude only vocabulary declarations, retaining every anonymous constraint.
    declarations = set(original.subjects(RDF.type, RDFS.Class))
    declarations.update(original.subjects(RDF.type, RDF.Property))
    assert declarations <= mapping.keys()
    rules = Graph()
    for triple in original:
        if triple[0] not in declarations:
            rules.add(triple)
    assert isomorphic(translate(rules), shapes), "Mapped constraints or fluent differ"
    counts = Counter()

    class Parity(suite["Shapes"]):
        def conforms(self, turtle):
            expected = super().conforms(turtle)
            data = Graph().parse(data=turtle, format="turtle")
            actual, _, message = validate(translate(data), shacl_graph=shapes)
            self.assertEqual(actual, expected, message)
            counts[actual] += 1
            return actual

    result = unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Parity))
    assert result.wasSuccessful() and not result.skipped
    assert counts == {True: 26, False: 24}, counts
    print("Mapped rules identical. Source parity for 26 conforming and 24 rejected inputs.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="Trusted Camayoc checkout (runs its test code)")
    args = parser.parse_args()
    shapes = Graph().parse(PROFILE / "shapes.ttl")
    names = json.loads((PROFILE / "iri-map.json").read_text())
    mapping = {URIRef(old): URIRef(new) for old, new in names.items()}
    # Keep the comparison graph pristine when pySHACL expands its input.
    check_examples(Graph() + shapes, mapping)
    if args.source:
        replay(args.source.resolve(), shapes, mapping)
