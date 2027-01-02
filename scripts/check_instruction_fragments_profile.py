# /// script
# requires-python = ">=3.12"
# dependencies = ["rdflib==7.1.4", "pyshacl==0.30.1"]
# ///
"""Validate the standalone instruction profile and its field-specific refusals."""
from pathlib import Path

from pyshacl import validate
from rdflib import Graph, Literal, Namespace, RDF, SH

PROFILE = Path(__file__).resolve().parents[1] / "profiles/instruction-fragments"
SHAPES = Graph().parse(PROFILE / "shapes.ttl")
EX = Namespace("https://example.org/instructions/")
Q = Namespace("https://w3id.org/intigraph/quechua/ns#")
PROV = Namespace("http://www.w3.org/ns/prov#")
SCHEMA = Namespace("https://schema.org/")


def example():
    return Graph().parse(PROFILE / "example.ttl")


def check(data, name, refusal=None):
    conforms, results, report = validate(data, shacl_graph=SHAPES, inference="none")
    messages = list(results.objects(None, SH.resultMessage))
    if conforms != (refusal is None) or (
        refusal and not any(refusal in str(message) for message in messages)
    ):
        raise AssertionError(f"{name}: expected {refusal or 'conformance'}\n{report}")
    print(f"PASS {name}")


def main():
    check(example(), "role with selector and fleet without selector")
    for field, message in [
        (PROV.wasDerivedFrom, "derived-from link"),
        (Q.scopeKind, "scope"),
        (Q.selector, "selector"),
        (SCHEMA.position, "position"),
        (RDF.value, "text"),
        (RDF.type, "hasInstructionFragment"),
    ]:
        data = example()
        data.remove((EX.review, field, None))
        check(data, f"missing {field}", message)

    for field, value, message in [
        (PROV.wasDerivedFrom, "source", "source record IRI"),
        (Q.scopeKind, "team", "scopeKind"),
        (Q.selector, " ", "selector"),
        (SCHEMA.position, "2", "integer position"),
        (RDF.value, "x" * 4001, "4,000 characters"),
        (RDF.value, "x\n" * 40 + "x", "40 lines"),
        (RDF.value, "\r\n" * 41, "40 lines"),
        (RDF.value, "x\ry", "line endings"),
    ]:
        data = example()
        data.set((EX.review, field, Literal(value)))
        check(data, f"invalid {message}", message)

    data = example()
    data.add((EX.overview, Q.selector, Literal("everyone")))
    check(data, "fleet with selector", "selector")
    data = example()
    data.add((EX.review, Q.scopeKind, Literal("agent")))
    check(data, "duplicate scope", "scopeKind")
    for scope in ("host", "agent", "harness"):
        data = example()
        data.set((EX.review, Q.scopeKind, Literal(scope)))
        check(data, f"{scope} with selector")
    for text in ("x" * 4000, "x\r\n" * 40, "x\n" * 39 + "x"):
        data = example()
        data.set((EX.review, RDF.value, Literal(text)))
        check(data, f"{len(text)} characters across {len(text.splitlines())} lines")


if __name__ == "__main__":
    main()
