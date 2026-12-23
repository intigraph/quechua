# Lemma terms

A `Lemma` is one condition that a competency question's answer depends on.
`fromQuestion` names the question, `level` says MUST, SHOULD or MAY, and `origin`
says whether a person or a model drafted it. `enforcedBy` names the shape, policy
or stored query that checks it, and `onPath` the property checked. Use the public
`schema:Question`, `schema:text` and `schema:creativeWorkStatus` for the rest.

Quechua declares the terms only. The admission shape belongs to the consumer that
uses them. `scripts/check_lemma_terms.py` keeps the published declarations equal
to the ones that consumer was reviewed against.
