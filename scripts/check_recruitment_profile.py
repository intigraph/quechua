# /// script
# requires-python = ">=3.12"
# dependencies = ["rdflib==7.1.4", "pyshacl==0.30.1"]
# ///
"""Check recruitment declarations and additive admission/refusal boundaries offline."""
from pathlib import Path
from rdflib import Graph, Namespace, RDF, RDFS, Literal
from rdflib.namespace import XSD
from pyshacl import validate

ROOT = Path(__file__).resolve().parents[1]
Q = Namespace('https://w3id.org/intigraph/quechua/ns#')
OLD = Namespace('https://scbrown.github.io/quechua/ns#')
EX = Namespace('https://example.org/')
TERMS = ('AgentType', 'harness', 'turnBudget', 'lifetimeSeconds',
         'capabilityProfile', 'verdictShape', 'stepPerformer', 'causalDepth',
         'focusVersion', 'assignsWorkflow')


def check():
    shapes = Graph().parse(ROOT / 'profiles/recruitment/shapes.ttl')
    catalog = Graph().parse(ROOT / 'ns-stable.ttl')
    for name in TERMS:
        for predicate in (RDF.type, RDFS.label, RDFS.comment, RDFS.domain, RDFS.range):
            assert set(shapes.objects(Q[name], predicate)) == set(catalog.objects(Q[name], predicate)), (name, predicate)
    data = Graph().parse(data='''
        @prefix q: <https://w3id.org/intigraph/quechua/ns#> .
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
    print('PASS recruitment declaration parity, valid data, legacy Policy/step/firing compatibility and nine refusal controls')


if __name__ == '__main__':
    check()
