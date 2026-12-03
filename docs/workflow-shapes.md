# Workflow admission shapes

`shapes/workflow.shapes.ttl` admits Shuttle 0.12.0 workflow definitions,
starts, transitions, steps and verifier registrations using SHACL Core.
It adds validation targets without changing the catalog or rewriting stored RDF.

The producer owns the wire contract. The checked-in `owners.json` is derived
from [`vocabulary._OWNERS` at v0.12.0](https://github.com/intigraph/shuttle/blob/v0.12.0/shuttle/vocabulary.py),
with the source commit and SHA-256. Every mapped class has a target and every
mapped property has a value-kind constraint. Foreign vocabulary admission in the
catalog checker is limited to these exact IRIs, rather than whole namespaces.

## Run type and compatibility

The canonical run type for future producers is the owner-map type,
`https://w3id.org/intigraph/quipu/ns#WorkflowRun`, with `core:sourceKind`.
This follows the published owner map; this PR does not migrate producer code.
Shuttle's [type discrepancy](https://github.com/intigraph/shuttle/issues/57)
remains a producer follow-up.

The compatibility boundary admits both actual 0.12.0 exports:

| Writer | Class namespace | sourceKind | runOf |
| --- | --- | --- | --- |
| Unpinned start | Quipu | required | workflow name IRI |
| Digest-pinned start | Quechua | optional | definition digest IRI |

`core:` is `https://w3id.org/intigraph/camayoc/core/ns#`.
Properties retain these exact producer-owned IRIs even on Quechua-typed nodes.
No Quechua property aliases or dual types are fabricated. Definitions target
both the published Quechua class and the unpinned Quipu class. Transition events
likewise admit the pinned Quechua and unpinned Quipu classes.

Runs require one IRI `runOf`, one plain-string `createdAt`, and at least one
string `currentState`. States and signatures have no maximum count: append-only
transition export accumulates both. Definitions require exactly one string
`rdf:value`, matching the registry's name/version and digest records. The JSON
record is opaque here; digest verification, schema validation and signature
verification remain the producer/reader's responsibility. Related definitions
and steps need not be present in the same graph, so links constrain IRI kind
without requiring local type assertions. Shapes are open to provenance and
Camayoc's finished-run metadata.

## Reproducible verification

Run `uv run --locked --script scripts/check_shapes.py --selftest`.
The checker validates real pinned/unpinned export fixtures, the two-address
published definition, append-only unions, missing fields, conflicting links,
invalid source tags and wrong value kinds for all mapped properties.

Start fixtures originate in
[Camayoc PR 332](https://github.com/intigraph/camayoc/pull/332), commit
`b76732d7285c8b8172bd6ce4032d0fb68b9dd86b`. The graph identity is replaced with
`https://example.org/window/shuttle/runs/2026-11`; RDF bytes are unchanged.
To regenerate from the unmodified Shuttle tag, set `PYTHONPATH` to that checkout
and run `uv run --no-project --with 'cryptography>=41' python
 tests/fixtures/shuttle-v0.12.0/generate.py` (on one line). The generator calls
real exporters, substitutes only the definition registry read, and never writes
to a service or opens signing keys.

## Deployment handoff

Publishing these files does not load a server. A deployment should add this file
to its reviewed exact shape-set manifest, verify the source commit and bytes,
retain the prior complete shape set, then use its normal shape loader. Verify
that the served vocabulary includes Quechua `WorkflowDefinition` and
`WorkflowRun`; publish and read back a disposable definition through the scoped
writer. Roll back by restoring and loading the prior complete manifest and
bytes. Removing shapes does not remove previously accepted RDF.
