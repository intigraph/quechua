# /// script
# requires-python = ">=3.12"
# dependencies = ["rdflib==7.1.4", "pyshacl==0.30.1"]
# ///
"""Offline drift and SHACL core controls for the capability admission artifact."""
import csv
from pathlib import Path

from rdflib import Graph, Literal, RDF, RDFS, URIRef

from check_shapes import NAMESPACE, check_terms, load_catalog

ROOT = Path(__file__).resolve().parents[1]
CLASSES = {
    "Command", "CommandCall", "Bind", "Receipt", "GovernedAsset",
    "GovernedCredential", "GovernedMessage", "GovernedMoneyMovement",
    "GovernedOutsideParty", "GovernedPerson", "GovernedSchedule",
}
PREFIXES = {
    "prov": "http://www.w3.org/ns/prov#",
    "schema": "https://schema.org/",
}


def check(root: Path) -> None:
    path = root / "profiles/capability/shapes.ttl"
    if not path.read_bytes().startswith((root / "shapes/capability.shapes.ttl").read_bytes()):
        raise ValueError("capability profile must start with the exact source shape bytes")
    graph = Graph().parse(path)
    declared = set(graph.subjects(RDF.type, RDFS.Class))
    expected = {URIRef(NAMESPACE + name) for name in CLASSES}
    if declared != expected:
        raise ValueError("capability profile must declare exactly the eleven capability classes")
    with (root / "trim/classes.tsv").open() as handle:
        rows = csv.reader((line for line in handle if not line.startswith("#")), delimiter="\t")
        found = set()
        for name, decision, relation, target, note in rows:
            if name not in CLASSES:
                continue
            if (decision, relation) != ("KEEP", "subClassOf"):
                raise ValueError(f"{name}: expected a kept subclass in trim/classes.tsv")
            prefix, local = target.split(":", 1)
            subject = URIRef(NAMESPACE + name)
            for predicate, value in (
                (RDFS.label, Literal(name)),
                (RDFS.subClassOf, URIRef(PREFIXES[prefix] + local)),
                (RDFS.comment, Literal(note)),
            ):
                if set(graph.objects(subject, predicate)) != {value}:
                    raise ValueError(f"{name}: {predicate} differs from trim/classes.tsv")
            found.add(name)
    if found != CLASSES:
        raise ValueError("trim/classes.tsv is missing capability classes")
    classes, properties = load_catalog(root)
    check_terms(path, graph, classes, properties, root)
    print("PASS capability prefix, eleven class declarations and SHACL core admission")


if __name__ == "__main__":
    check(ROOT)
