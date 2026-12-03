"""Producer parity and refusal controls, run by check_shapes.py in CI."""
import json
from pathlib import Path

from pyshacl import validate
from rdflib import Graph, Literal, Namespace, RDF, SH, URIRef

Q = Namespace('https://w3id.org/intigraph/quechua/ns#')
QP = Namespace('https://w3id.org/intigraph/quipu/ns#')
CORE = Namespace('https://w3id.org/intigraph/camayoc/core/ns#')
RUN = URIRef('urn:shuttle:run:eph-demo')


def check(root: Path):
    shapes = Graph().parse(root / 'shapes/workflow.shapes.ttl')
    fixtures = root / 'tests/fixtures/shuttle-v0.12.0'
    owners = json.loads((fixtures / 'owners.json').read_text())['owners']
    targets = set(shapes.objects(None, SH.targetClass))
    paths = set(shapes.objects(None, SH.path))
    for name, owner in owners.items():
        term = URIRef(owner + name)
        if term not in (targets if owner == str(QP) else paths):
            raise ValueError(f'workflow: producer-owned term missing: {term}')
    assert {Q.WorkflowDefinition, Q.WorkflowRun} <= targets

    def conforms(data):
        return validate(data, shacl_graph=shapes)[0]

    published = Graph().parse(fixtures / 'definition.ttl')
    assert conforms(published), 'workflow: real published definition refused'
    assert len(set(published.subjects(RDF.type, Q.WorkflowDefinition))) == 2
    count = 0
    for kind in ('pinned', 'unpinned'):
        fixture = json.loads((fixtures / (kind + '.json')).read_text())
        data = Graph().parse(data=fixture['export']['turtle'], format='turtle')
        if not conforms(data):
            raise ValueError(f'workflow: real {kind} export refused')
        # Append-only starts and transitions retain both states/signatures.
        data.add((RUN, CORE.currentState, Literal('archived')))
        data.add((RUN, CORE.signature, Literal('b' * 128)))
        assert conforms(data), 'workflow: accumulated states/signatures refused'
        for name in ('runOf', 'createdAt', 'currentState'):
            bad = Graph() + data
            bad.remove((RUN, CORE[name], None))
            assert not conforms(bad), f'workflow: missing {name} accepted'
            count += 1
        bad = Graph() + data
        bad.add((RUN, CORE.runOf, URIRef('urn:another:definition')))
        assert not conforms(bad), 'workflow: ambiguous runOf accepted'
        bad = Graph() + data
        bad.add((RUN, CORE.runOf, Literal('not-an-iri')))
        assert not conforms(bad), 'workflow: literal runOf accepted'
        bad = Graph() + data
        bad.add((RUN, CORE.sourceKind, Literal('guessed')))
        assert not conforms(bad), 'workflow: unknown sourceKind accepted'
        if kind == 'unpinned':
            bad = Graph() + data
            bad.remove((RUN, CORE.sourceKind, None))
            assert not conforms(bad), 'workflow: unpinned sourceKind missing'
        count += 3
    # Definition publication asserts rdf:value on name and digest addresses.
    for target in (Q.WorkflowDefinition, QP.WorkflowDefinition):
        subject = URIRef('urn:shuttle:definition:example:1')
        data = Graph()
        data.add((subject, RDF.type, target))
        assert not conforms(data), 'workflow: definition without record accepted'
        data.add((subject, RDF.value, Literal('{"name":"example"}')))
        assert conforms(data), 'workflow: published definition refused'
        data.add((subject, RDF.value, Literal('{"name":"conflict"}')))
        assert not conforms(data), 'workflow: ambiguous definition accepted'
    # Every owned property has an effective value-kind refusal, even in isolation.
    for name, owner in owners.items():
        if owner != str(CORE):
            continue
        subject = URIRef('urn:example:property-control')
        node = next(shapes.subjects(SH.path, URIRef(owner + name)))
        iri = (node, SH.nodeKind, SH.IRI) in shapes
        data = Graph()
        data.add((subject, URIRef(owner + name), URIRef('urn:example:value') if iri else Literal('value')))
        assert conforms(data), f'workflow: {name} positive control failed'
        data.remove((subject, URIRef(owner + name), None))
        data.add((subject, URIRef(owner + name), Literal('wrong-kind') if iri else URIRef('urn:example:value')))
        assert not conforms(data), f'workflow: {name} wrong value kind accepted'
    print(f'Workflow shapes: two real exports conform; {count} run refusal controls and all owned-property kinds checked')
