# Work levels and job orders

Load only [shapes.ttl](shapes.ttl) as the SHACL shapes graph. Remove it to
disable the profile. The [example](example.ttl) is data for validation.
Run the offline checks from the repository root with
`uv run --locked --script scripts/check_seed_levels_profile.py`.

Only subjects of `q:workLevel` opt in. The prefix `q:` denotes
`https://w3id.org/intigraph/quechua/ns#`. Leave the existing item type
(such as `schema:Action`) and issue category unchanged. The separate
`q:level` property describes a lemma's obligation.

Choose exactly one string for the work level. Text fields take nonblank
strings. Include the types of referenced decisions and requirements in
the data graph so validation works without inference.

| Work level | Required fields |
| --- | --- |
| epic | `q:outcome` and a measurable `q:doneWhen` |
| design | At least one `dcterms:references` IRI identifying a `q:Decision` |
| specification | One or more `q:hasRequirement` links to `q:Requirement` nodes, each with `schema:text` and `q:check` |
| task | `q:goal`, `q:before`, `q:check`, exactly one `q:doneAt` (merge or install), and either a `q:satisfies` IRI identifying a `q:Requirement` or inline `q:requirementText` |

## Job orders

Use a separate `q:jobOrder` link for each job. Each order is a resource
with exactly one `q:endsWith` string chosen from `branch`, `draft pull request`,
`pull request` and `report`. An order may include any number of the following
fields.

| Field | Meaning |
| --- | --- |
| `q:expectedPath` | One file path expected to change |
| `q:mustNot` | One prohibited action |
| `q:givenFact` | One fact supplied by the author |
| `dcterms:requires` | IRI of a resource the worker must read |
| `dcterms:references` | IRI of a settled `q:Decision` |

In the example, the edit produces a draft pull request. The review produces
a report and has zero expected paths. The task stays open until installation.
