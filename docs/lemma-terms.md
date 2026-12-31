# Lemma terms

A `Lemma` is one condition that a competency question's answer depends on.
`fromQuestion` names the question, `level` says MUST, SHOULD or MAY, and `origin`
says whether a person or a model drafted it. `enforcedBy` names the shape, policy
or stored query that checks it, and `onPath` the property checked. `decidedBy`
names who accepted or rejected it. Use the public `schema:Question`,
`schema:text`, `schema:creativeWorkStatus` and `schema:Person` for the rest.

Quechua owns the terms and the admission shape, `LemmaShape`. The shape is in the
opt-in [lemma profile](../profiles/lemma/README.md). Consumers reference both and
keep no copy of either.

`tests/fixtures/lemma-terms.ttl` is the reviewed contract.
`scripts/check_lemma_terms.py` keeps the published declarations equal to it, and
`scripts/check_lemma_profile.py` does the same for the profile.
