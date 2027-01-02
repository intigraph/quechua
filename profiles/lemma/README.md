# Lemma admission profile

`shapes.ttl` publishes `https://w3id.org/intigraph/quechua/ns#LemmaShape`, the
shared admission shape for `Lemma`, with the declarations of the terms it uses.
[Lemma terms](../../docs/lemma-terms.md) explains the terms. The profile is
opt-in: publishing it loads no shape, accepts no lemma and activates no enforcer.

| property | count | admitted values |
| --- | --- | --- |
| `schema:text` | 1 | non-blank text |
| `level` | 1 | `MUST`, `SHOULD`, `MAY` |
| `fromQuestion` | 1 or more | a `schema:Question` |
| `enforcedBy` | any | an IRI |
| `onPath` | any | an IRI |
| `origin` | 1 | `person`, `model` |
| `schema:creativeWorkStatus` | 1 | `proposed`, `accepted`, `rejected` |
| `decidedBy` | 1 once decided, otherwise 0 | a `schema:Person` |

## Only a person decides

A model may draft a lemma. An accepted or rejected lemma names exactly one
`schema:Person` in `decidedBy`; a proposed one names nobody. A decider typed only
as a software agent, an organization or an unspecified agent is refused. `origin`
keeps its value after the decision.

The data being validated must include the decider's `schema:Person` type. A store
that uses its own person class also has to assert `schema:Person`.

The shape checks who is named, not who wrote the name. Proof that the person
really decided has to come from a review or a signed decision.

`decidedBy` is a Quechua term because no public one fits. `prov:wasAttributedTo`
would say that the person produced the lemma, which is false for a model's draft.

## Use and checks

Pin `profiles/lemma/shapes.ttl` at a release tag. The file includes
`Lemma rdfs:subClassOf prov:Entity`, which is otherwise in the opt-in
`alignments.ttl`; it is inferential, so check its effect on type queries first.

`example.ttl` has one conforming lemma in each status. This command checks parity
with the reviewed contract, the examples and the refusals, all offline:

```sh
uv run --locked --script scripts/check_lemma_profile.py
```
