"""Published lemma terms equal the declarations in the reviewed contract.

Run by publish_stable_namespace.py in CI, which owns the locked dependencies.
"""

from pathlib import Path

from rdflib import OWL, RDF, RDFS, Graph, Literal, Namespace, URIRef

from publish_stable_namespace import mapped

IQ = Namespace("https://w3id.org/intigraph/quechua/ns#")
NAMES = {"Lemma", "level", "fromQuestion", "enforcedBy", "onPath", "origin", "decidedBy"}


def about(graph: Graph) -> set:
    return {t for t in graph if t[0] in {IQ[name] for name in NAMES}}


def check(contract: Graph, stable: Graph, alignments: Graph) -> None:
    """The stable catalog plus the opt-in alignments carry the contract's terms, no more or less.

    The contract also holds LemmaShape, which check_lemma_profile.py checks.
    """
    declared = {s for kind in (RDFS.Class, RDF.Property) for s in contract.subjects(RDF.type, kind)}
    if declared != {IQ[name] for name in NAMES}:
        raise ValueError("the contract does not declare exactly the lemma terms")
    wanted = about(contract)
    aligned = Graph()
    for triple in alignments:
        aligned.add(tuple(mapped(node) for node in triple))
    published = about(stable) | about(aligned)
    if published != wanted:
        raise ValueError(
            f"lemma terms differ from the contract: {sorted(wanted - published)} missing, "
            f"{sorted(published - wanted)} unexpected"
        )
    if (IQ.Lemma, RDFS.subClassOf, None) in stable:
        raise ValueError("subClassOf is inferential and belongs in alignments.ttl only")


def verify(root: Path) -> None:
    contract = Graph().parse(root / "tests/fixtures/lemma-terms.ttl")
    stable = Graph().parse(root / "ns-stable.ttl")
    alignments = Graph().parse(root / "alignments.ttl")
    check(contract, stable, alignments)
    controls = {
        "missing term": lambda g: g.remove((IQ.origin, None, None)),
        "changed range": lambda g: g.set((IQ.fromQuestion, RDFS.range, URIRef("https://schema.org/Thing"))),
        "changed meaning": lambda g: g.set((IQ.level, RDFS.comment, Literal("something else"))),
        "added range": lambda g: g.add((IQ.enforcedBy, RDFS.range, RDFS.Resource)),
        "deprecated term": lambda g: g.add((IQ.onPath, OWL.deprecated, Literal(True))),
        "inference in the catalog": lambda g: g.add(
            (IQ.Lemma, RDFS.subClassOf, URIRef("http://www.w3.org/ns/prov#Entity"))
        ),
    }
    for name, mutate in controls.items():
        changed = Graph() + stable
        mutate(changed)
        try:
            check(contract, changed, alignments)
        except ValueError:
            print(f"Rejected: {name}")
        else:
            raise AssertionError(f"control {name} was accepted")
    try:
        check(contract, stable, Graph())
    except ValueError:
        print("Rejected: missing alignment")
    else:
        raise AssertionError("control missing alignment was accepted")
    print(f"Lemma terms valid: {len(NAMES)} terms match the contract; {len(controls) + 1} controls rejected")
