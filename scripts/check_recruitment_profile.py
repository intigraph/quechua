# /// script
# requires-python = ">=3.12"
# dependencies = ["rdflib==7.1.4", "pyshacl==0.30.1"]
# ///
"""Check recruitment declarations and additive admission/refusal boundaries offline."""
from hashlib import sha256
from pathlib import Path
from rdflib import Graph, Namespace, RDF, Literal
from rdflib.namespace import XSD
from pyshacl import validate

ROOT = Path(__file__).resolve().parents[1]
Q = Namespace('http://aegis.gastown.local/ontology/')
STABLE = Namespace('https://w3id.org/intigraph/quechua/ns#')
OLD = Namespace('https://scbrown.github.io/quechua/ns#')
EX = Namespace('https://example.org/')
TERMS = ('AgentType', 'harness', 'turnBudget', 'lifetimeSeconds',
         'capabilityProfile', 'verdictShape', 'stepPerformer', 'causalDepth',
         'focusVersion', 'assignsWorkflow')


# Proposal 80: profiles/recruitment/README.md records the served read-back.
# Pin bytes as well as RDF semantics: a namespace rewrite must fail CI.
SERVED_SHA256 = '726d261f43142ed9db709c62d7cd29f9837460c6b94782ab36fd106b451f8bca'


def check():
    assert sha256((ROOT / 'profiles/recruitment/shapes.ttl').read_bytes()).hexdigest() == SERVED_SHA256, 'proposal 80 served bytes drifted'
    shapes = Graph().parse(ROOT / 'profiles/recruitment/shapes.ttl')
    assert len(shapes) == 113
    for filename, namespace in (('ns.ttl', OLD), ('ns-stable.ttl', STABLE)):
        catalog = Graph().parse(ROOT / filename)
        for name in TERMS:
            if name != 'assignsWorkflow':  # This declaration predates proposal 80.
                assert not list(catalog.triples((namespace[name], None, None))), name
    for namespace in (OLD, STABLE):
        assert not any(str(node).startswith(str(namespace)) for triple in shapes for node in triple)
    data = Graph().parse(data='''
        @prefix q: <http://aegis.gastown.local/ontology/> .
        @prefix x: <https://example.org/> .
        @prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
        @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
        x:type a q:AgentType ; rdfs:label "review" ; q:harness "codex" ;
          q:turnBudget "40"^^xsd:positiveInteger ; q:lifetimeSeconds "600"^^xsd:positiveInteger ;
          q:capabilityProfile x:capabilities ; q:verdictShape x:report .
        x:step a q:Transition ; q:stepPerformer x:type .
        x:workflow a q:WorkflowDefinition .
        x:reaction a q:Reaction ; q:assignsWorkflow x:workflow .
        x:policy a q:Policy ; q:assignsWorkflow x:workflow .
        x:firing a q:ReactionFiring ; q:causalDepth "0"^^xsd:nonNegativeInteger ; q:focusVersion "abc" .
        x:oldFiring a q:ReactionFiring .
        x:oldStep a q:Step .
    ''', format='turtle')
    def conforms(g):
        return validate(g, shacl_graph=shapes, inference='none')[0]
    assert conforms(data)
    mutations = [
        (EX.type, Q.turnBudget, Literal(-1, datatype=XSD.integer)),
        (EX.type, Q.lifetimeSeconds, Literal('600')),
        (EX.type, Q.capabilityProfile, Literal('profile')),
        (EX.type, Q.verdictShape, None),
        (EX.step, Q.stepPerformer, EX.unknown),
        (EX.reaction, Q.assignsWorkflow, EX.unknown),
        (EX.firing, Q.causalDepth, Literal(-1, datatype=XSD.integer)),
        (EX.firing, Q.focusVersion, Literal('')),
    ]
    for subject, predicate, value in mutations:
        changed = Graph()
        for t in data: changed.add(t)
        changed.remove((subject, predicate, None))
        if value is not None: changed.add((subject, predicate, value))
        assert not conforms(changed), (subject, predicate)
    changed = Graph()
    for t in data: changed.add(t)
    changed.remove((EX.step, RDF.type, Q.Transition))
    assert not conforms(changed)
    print('PASS proposal 80 byte pin, namespace separation, valid data, legacy Policy/step/firing compatibility and nine refusal controls')


if __name__ == '__main__':
    check()
