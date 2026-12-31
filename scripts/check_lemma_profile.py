# /// script
# requires-python = ">=3.12"
# dependencies = ["rdflib==7.1.4", "pyshacl==0.30.1"]
# ///
"""Offline contract parity, example and refusal controls for the shared lemma profile."""
from pathlib import Path

from pyshacl import validate
from rdflib import RDF, RDFS, SH, XSD, BNode, Graph, Literal, Namespace, URIRef
from rdflib.compare import isomorphic

ROOT = Path(__file__).resolve().parents[1]
IQ = Namespace("https://w3id.org/intigraph/quechua/ns#")
SCHEMA = Namespace("https://schema.org/")
PROV = Namespace("http://www.w3.org/ns/prov#")
EX = Namespace("https://example.org/lemma/")
STATUS = SCHEMA.creativeWorkStatus
# The profile names nothing outside these, except the articles rdfs:seeAlso links.
ALLOWED = tuple(map(str, (IQ, SCHEMA, PROV, SH, RDF, RDFS, XSD)))


def check_parity(profile: Graph, contract: Graph) -> None:
    """The published graph is the reviewed one, and it names no private vocabulary."""
    if not isomorphic(profile, contract):
        raise ValueError("lemma profile differs from the reviewed contract")
    for triple in profile:
        for node in triple:
            if (isinstance(node, URIRef) and not str(node).startswith(ALLOWED)
                    and triple[1] != RDFS.seeAlso):
                raise ValueError(f"lemma profile names an IRI outside the public vocabularies: {node}")


def refused_by(data: Graph, shapes: Graph) -> set:
    """What refused the data: a property path, or the shape itself for the status rule."""
    conforms, results, _ = validate(data, shacl_graph=shapes, inference="none")
    if conforms:
        return set()
    return {results.value(result, SH.resultPath) or results.value(result, SH.sourceShape)
            for result in results.subjects(RDF.type, SH.ValidationResult)}


def changed(data: Graph, subject, predicate, *values) -> Graph:
    """A copy whose subject has exactly these values for the predicate."""
    copy = Graph() + data
    copy.remove((subject, predicate, None))
    for value in values:
        copy.add((subject, predicate, value))
    return copy


def controls(data: Graph) -> list:
    """(name, data, the constraint or set of constraints that must refuse it)."""
    shape = IQ.LemmaShape
    second = Graph() + data
    second.add((EX.other, RDF.type, SCHEMA.Person))
    second.add((EX.accepted, IQ.decidedBy, EX.other))
    cases = [
        ("missing text", changed(data, EX.proposed, SCHEMA.text), SCHEMA.text),
        ("blank text", changed(data, EX.proposed, SCHEMA.text, Literal(" \n")), SCHEMA.text),
        ("two texts", changed(data, EX.proposed, SCHEMA.text, Literal("a"), Literal("b")), SCHEMA.text),
        ("missing level", changed(data, EX.proposed, IQ.level), IQ.level),
        ("unknown level", changed(data, EX.proposed, IQ.level, Literal("must")), IQ.level),
        ("two levels", changed(data, EX.proposed, IQ.level, Literal("MUST"), Literal("MAY")), IQ.level),
        ("no question", changed(data, EX.proposed, IQ.fromQuestion), IQ.fromQuestion),
        ("untyped question", changed(data, EX.proposed, IQ.fromQuestion, EX.unknown), IQ.fromQuestion),
        ("literal enforcer", changed(data, EX.accepted, IQ.enforcedBy, Literal("a shape")), IQ.enforcedBy),
        ("blank enforcer", changed(data, EX.accepted, IQ.enforcedBy, BNode()), IQ.enforcedBy),
        ("literal path", changed(data, EX.accepted, IQ.onPath, Literal("chose")), IQ.onPath),
        ("missing origin", changed(data, EX.proposed, IQ.origin), IQ.origin),
        ("unknown origin", changed(data, EX.proposed, IQ.origin, Literal("team")), IQ.origin),
        ("missing status", changed(data, EX.proposed, STATUS), STATUS),
        ("unknown status", changed(data, EX.proposed, STATUS, Literal("draft")), {STATUS, shape}),
        ("two statuses", changed(data, EX.accepted, STATUS, Literal("accepted"), Literal("rejected")), STATUS),
        ("accepted by nobody", changed(data, EX.accepted, IQ.decidedBy), shape),
        ("rejected by nobody", changed(data, EX.rejected, IQ.decidedBy), shape),
        ("proposed with a decider", changed(data, EX.proposed, IQ.decidedBy, EX.reviewer), shape),
        ("two deciders", second, IQ.decidedBy),
        ("decider given as text", changed(data, EX.accepted, IQ.decidedBy, Literal("Ana")), IQ.decidedBy),
        ("untyped decider", changed(data, EX.accepted, IQ.decidedBy, EX.unknown), IQ.decidedBy),
    ]
    for lemma in (EX.accepted, EX.rejected):
        for name, kind in (("prov:SoftwareAgent", PROV.SoftwareAgent), ("prov:Agent", PROV.Agent),
                           ("schema:SoftwareApplication", SCHEMA.SoftwareApplication),
                           ("schema:Organization", SCHEMA.Organization)):
            copy = changed(data, lemma, IQ.decidedBy, EX.actor)
            copy.add((EX.actor, RDF.type, kind))
            cases.append((f"{str(lemma)[len(EX):]} by a {name}", copy, IQ.decidedBy))
    # A decision recorded under another vocabulary's property is no decision here.
    foreign = changed(data, EX.accepted, IQ.decidedBy)
    foreign.add((EX.accepted, URIRef("https://example.org/other#decidedBy"), EX.reviewer))
    cases.append(("decider under a foreign property", foreign, shape))
    return cases


def main() -> None:
    profile = Graph().parse(ROOT / "profiles/lemma/shapes.ttl")
    contract = Graph().parse(ROOT / "tests/fixtures/lemma-terms.ttl")
    check_parity(profile, contract)
    leaked = Graph() + profile
    leaked.add((IQ.LemmaShape, SH.targetClass, URIRef("https://example.org/private#Lemma")))
    weakened = Graph() + profile
    weakened.remove((None, SH["class"], SCHEMA.Person))
    # The leaked graph is its own contract, so only the namespace rule can refuse it.
    for name, graph, reviewed in (("weakened shape", weakened, contract), ("private IRI", leaked, leaked)):
        try:
            check_parity(graph, reviewed)
        except ValueError:
            print(f"Rejected: {name}")
        else:
            raise AssertionError(f"control {name} was accepted")

    data = Graph().parse(ROOT / "profiles/lemma/example.ttl")
    statuses = {str(status) for status in data.objects(None, STATUS)}
    if statuses != {"proposed", "accepted", "rejected"}:
        raise ValueError(f"the examples do not cover every status: {sorted(statuses)}")
    if refused := refused_by(data, profile):
        raise ValueError(f"the examples do not conform: {refused}")
    print("PASS valid proposed, accepted and rejected lemmas")

    cases = controls(data)
    for name, graph, expected in cases:
        expected = expected if isinstance(expected, set) else {expected}
        refused = refused_by(graph, profile)
        if refused != expected:
            raise AssertionError(f"{name}: expected refusal by {expected}, got {refused or 'acceptance'}")
        print(f"Rejected: {name}")
    # Without the person constraint a software decider passes, so that constraint does the work.
    software = next(graph for name, graph, _ in cases if name == "accepted by a prov:SoftwareAgent")
    if refused_by(software, weakened):
        raise AssertionError("the person constraint is not what refuses a software decider")
    print(f"PASS lemma profile: contract parity, public IRIs only, {len(cases)} refusals")


if __name__ == "__main__":
    main()
