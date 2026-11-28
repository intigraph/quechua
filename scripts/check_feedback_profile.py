# /// script
# requires-python = ">=3.12"
# dependencies = ["rdflib==7.1.4", "pyshacl==0.30.1"]
# ///
"""Offline controls for the optional, closed feedback profile; no live writes."""
from pathlib import Path

from pyshacl import validate
from rdflib import Graph, Literal, Namespace, RDF, RDFS, SH, URIRef, XSD

Q = Namespace("https://w3id.org/intigraph/quechua/ns#")
PROV = Namespace("http://www.w3.org/ns/prov#")
GROUP = URIRef("https://example.org/feedback/group")
SHAPES = Graph().parse(Path(__file__).resolve().parents[1] / "profiles/feedback/shapes.ttl")


def fixture(category="rejected-call"):
    data = Graph()
    for predicate, value in [
        (RDF.type, Q.DesireGroup),
        (RDFS.label, Literal("desire-group-" + "a" * 64)),
        (Q.feedbackCategory, Literal(category)),
        (Q.groupKey, Literal("a" * 64)),
        (Q.feedbackPattern, Literal("rejected-call:sha256:" + "b" * 64)),
        (Q.occurrenceCount, Literal(2)),
        (Q.firstSeen, Literal("2026-01-01T00:00:00Z", datatype=XSD.dateTime)),
        (Q.lastSeen, Literal("2026-01-02T00:00:00Z", datatype=XSD.dateTime)),
        (Q.groupingVersion, Literal("1")),
        (Q.sourceKind, Literal("observed")),
        (PROV.wasDerivedFrom, URIRef("https://example.org/feedback/source")),
        (PROV.wasGeneratedBy, URIRef("https://example.org/feedback/episode")),
        (Q.trackedBy, URIRef("https://example.org/work/item")),
    ]:
        data.add((GROUP, predicate, value))
    if category == "rejected-call":
        data.add((GROUP, Q.rejectionReason, Literal("rejection:sha256:" + "c" * 64)))
    return data


def conforms(data, expected, name):
    actual, _, report = validate(data, shacl_graph=SHAPES, inference="none")
    if bool(actual) != expected:
        raise AssertionError(f"{name}: expected {expected}\n{report}")
    print(f"PASS {name}")


def main():
    assert (Q.DesireGroup, RDFS.label, Literal("DesireGroup")) in SHAPES
    assert (Q.DesireGroup, RDFS.subClassOf, PROV.Entity) in SHAPES
    assert (Q.DesireGroupShape, SH.closed, Literal(True)) in SHAPES
    conforms(fixture(), True, "valid rejection with writer provenance")
    conforms(fixture("access-request"), True, "request is not authorization")
    for predicate, value, name in [
        (Q.rawTranscript, Literal("raw"), "extra transcript refused"),
        (Q.rawCommand, Literal("raw"), "extra command refused"),
        (Q.session, Literal("raw"), "extra session refused"),
        (Q.groupKey, Literal("raw-key"), "raw identity refused"),
        (Q.feedbackCategory, Literal("unknown"), "unknown category refused"),
        (Q.occurrenceCount, Literal(0), "empty count refused"),
        (Q.feedbackPattern, Literal("x" * 513), "pattern bound"),
        (Q.rejectionReason, Literal("x" * 1025), "reason bound"),
        (Q.groupingVersion, Literal("x" * 65), "version bound"),
        (Q.sourceKind, Literal("inferred"), "observed only"),
        (Q.trackedBy, Literal("not-an-iri"), "work item IRI"),
        (PROV.wasDerivedFrom, Literal("not-an-iri"), "source IRI"),
    ]:
        data = fixture()
        data.set((GROUP, predicate, value))
        conforms(data, False, name)
    data = fixture()
    data.remove((GROUP, Q.rejectionReason, None))
    conforms(data, False, "rejection requires reason")
    for category in ("env-need", "turn-pattern", "missing-command"):
        conforms(fixture(category), True, category)
    # A closed-shape mutant must fail the extra-field control.
    open_shapes = Graph()
    for triple in SHAPES:
        open_shapes.add(triple)
    open_shapes.set((Q.DesireGroupShape, SH.closed, Literal(False)))
    data = fixture()
    data.add((GROUP, Q.rawTranscript, Literal("raw")))
    actual, _, _ = validate(data, shacl_graph=open_shapes, inference="none")
    assert actual, "mutant control did not discriminate shape closure"
    print("PASS closed-shape mutant discriminates")


if __name__ == "__main__":
    main()
