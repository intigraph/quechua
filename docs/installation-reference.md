# Quechua

A shared vocabulary for knowledge, governance, and code intelligence.

- Namespace: `https://scbrown.github.io/quechua/ns#`
- Prefix: `quechua:`
- [Human-readable catalog](https://scbrown.github.io/quechua/ns)
- [Turtle vocabulary](https://scbrown.github.io/quechua/ns.ttl)

<a id="candidate-stable-namespace"></a>

### Stable namespace

The permanent namespace is `https://w3id.org/intigraph/quechua/ns#`.
Its [registered redirect](https://w3id.org/intigraph/quechua/ns) serves Turtle
for `Accept: text/turtle`, JSON-LD for `Accept: application/ld+json`, and HTML
otherwise. The additive [Turtle catalog](https://github.com/intigraph/quechua/blob/main/ns-stable.ttl)
and [HTML catalog](https://github.com/intigraph/quechua/blob/main/ns-stable.html)
preserve every declaration and annotation, with explicit one-to-one
`owl:sameAs` links from the existing identifiers. The earlier `tallygraph`
namespace was a candidate; it is not the registered namespace.

The existing catalog documents and consumers' stored identifiers are unchanged.
Publishing these files does not install aliases into a consumer or migrate its
data. A consumer must prove its query and validation behavior before changing
namespaces. In particular, property aliases need a supported property-equivalence
mechanism; identity links alone do not guarantee predicate rewriting.

Regenerate and verify the additive representations after a catalog change:

```sh
uv run --locked --script scripts/publish_stable_namespace.py --write --selftest
```

- [Work-item SHACL shapes](https://scbrown.github.io/quechua/shapes/work-item.shapes.ttl)
- [Action governance SHACL shapes](https://scbrown.github.io/quechua/shapes/action-governance.shapes.ttl)
- [Observation governance SHACL shapes](https://scbrown.github.io/quechua/shapes/observation-governance.shapes.ttl)
- [Camayoc SHACL shapes](https://scbrown.github.io/quechua/shapes/camayoc.shapes.ttl)
- [Ontology SHACL shapes](https://scbrown.github.io/quechua/shapes/ontology.shapes.ttl)
- [Alignments to public vocabularies](https://scbrown.github.io/quechua/alignments.ttl)

The catalog declares 136 classes and 310 properties extracted from
the loaded shape sets. It is an initial publication, not a complete validation
schema. Publishing these declarations does not migrate a store, enable
inference, or change instance identifiers.

Instance identifiers remain independent of the vocabulary namespace. Existing
integrations need compatibility checks before changing the terms they use.

## A thin profile over public vocabularies

Quechua keeps only the terms no public vocabulary covers: governance and trust
(verdicts, verification, attestations, certification), decisions and their
precedents, blockers and how they resolve, golden paths and trajectories,
failure knowledge, and workflow runs checked against their definitions.
Everything else is a public term with a pointer to it. The preference order is
a W3C Recommendation, then schema.org, then another public vocabulary.

Each term's decision is a row in `trim/classes.tsv` or `trim/properties.tsv`
(see [trim/README.md](https://github.com/scbrown/quechua/blob/main/trim/README.md)):

- **Kept** terms are aligned to their nearest public parent or match in
  `alignments.ttl` (`rdfs:subClassOf`, `rdfs:subPropertyOf`, `skos:closeMatch`).
  The alignments are a separate file because subclass axioms are inferential:
  loading them changes what a store's type queries return, so a consumer opts in.
- **Replaced** terms stay declared in `ns.ttl`, marked `owl:deprecated true`
  with `dcterms:isReplacedBy` naming the public term to use instead.
- **Homelab-specific** terms stay declared and deprecated, with a comment and
  no public replacement.

No term is removed, so every published IRI still resolves. The replacement
targets are checked offline against pinned term lists in `vocab/`, derived from
the sources and sha256 digests in `vocab/SOURCES.tsv`.

## Shapes

`action-governance.shapes.ttl` applies Quechua's provenance, terminal outcome,
and blocker constraints to public `schema:Action` records. Its blocker targets
must also be Actions. Tracker status, priority, revisions, comments, and calendar
mechanics belong in a separate tracker profile. Loading this governance profile
requires every Action in the validation scope to carry `sourceKind`; publication
alone does not enable it in a store.

`observation-governance.shapes.ttl` applies the same provenance floor to
`sosa:Observation`. Specialized Steps and UsageRecords retain their Quechua
types: a Step must also assert `schema:Action`, and a UsageRecord must also
assert `sosa:Observation`. Their Camayoc shapes require those type assertions
explicitly, so floor selection does not depend on subclass inference. A plain
Action needs no trajectory; a plain observation needs no token count. Validate
existing records before activating these constraints. Other compatibility
targets retain their current behavior.

`shapes/` holds SHACL shapes over the catalog's terms. The first set,
`work-item.shapes.ttl`, covers tracker-agnostic work: a `WorkItem`, the scope
it grants, the `Blocker`s it waits on, and the `Observation`s a tracker
projection records. `camayoc.shapes.ttl` covers the records a reader trusts:
decisions, verifications, execution paths, requirements and metrics, golden
paths and cost accounting. `ontology.shapes.ttl` covers the general graph:
infrastructure, code and repositories, documents and media collections,
failure knowledge, and directives with the policies that govern them. Shapes
that depend on crew and personal terms not yet in the catalog are omitted.
`shapes/examples/` has a conforming example for each file.

The shapes keep their deliberate posture: strict on the `sourceKind`
provenance tag, permissive elsewhere. Scope is optional, because unknown scope
advises and never blocks. Shape IRIs share the namespace but are not
vocabulary terms.

## Lemmas

A `Lemma` is one condition that a competency question's answer depends on.
`fromQuestion` names the question, `level` says MUST, SHOULD or MAY, and `origin`
says whether a person or a model drafted it. `enforcedBy` names the shape, policy
or stored query that checks it, and `onPath` the property checked. Use the public
`schema:Question`, `schema:text` and `schema:creativeWorkStatus` for the rest.

Quechua declares the terms only. The admission shape belongs to the consumer that
uses them. `scripts/check_lemma_terms.py` keeps the published declarations equal
to the ones that consumer was reviewed against.

## Valid time

[profiles/valid-time.json](https://github.com/scbrown/quechua/blob/main/profiles/valid-time.json) declares per-class source
properties for valid-time projection. The [profile contract](https://github.com/scbrown/quechua/blob/main/profiles/README.md)
covers tracker lifetimes, activities, calendar entries and point observations,
with an offline reference resolver. Adoption is explicit; publishing this file
does not change serving shapes or existing producers.

## Scheduled jobs

The opt-in [scheduled-job profile](https://github.com/scbrown/quechua/blob/main/profiles/scheduled-jobs/README.md) uses
Schema.org Event, Schedule and Action for recurring operational work. Its
validator checks an example and individual refusal cases, including unrelated
data controls. Publishing it does not load a store policy or activate jobs.

## Data catalog

The [data-map profile](https://github.com/scbrown/quechua/blob/main/profiles/data-catalog/README.md) uses public DCAT3 and
Schema.org types. General Catalog, DatasetSeries and source-code metadata remain
permissive; strict constraints require an explicit `dct:conformsTo` shape marker.
An offline admission reference additionally requires that marker and exact
query/source identities, including when removing a marker avoids a SHACL target.
Publishing this profile neither loads a store policy nor authorizes SQL or reads.

## Releases and pinning

The Pages copy of `ns.ttl` follows `main` and changes without notice. To pin,
use a release: each `vX.Y.Z` tag publishes `quechua-ns-vX.Y.Z.ttl` and
`SHA256SUMS.txt`. The file declares its own version as `owl:versionInfo` on
`<https://scbrown.github.io/quechua/ns>`, and the release refuses a tag that
disagrees with it. Changes are listed in [CHANGELOG.md](https://github.com/scbrown/quechua/blob/main/CHANGELOG.md). Removing
or renaming a term is a major version.

GitHub Pages serves the repository root. The namespace document is `ns.html`;
its extensionless URL must be checked after deployment. It links to `ns.ttl`
as its machine-readable alternative.

## Validation

Run `uv run --locked --script scripts/check_shapes.py --selftest` to check that
every term a shape uses is declared in `ns.ttl`, and that the conforming examples
validate while each invalid variant fails on the constraint it breaks.

Run `uv run --locked --script scripts/check_catalog.py --selftest` to parse the
Turtle, check declaration types and labels, and compare its terms with the HTML
anchors. The command also verifies rejection of eleven deliberately invalid copies.

Run `uv run --locked --script scripts/trim.py --selftest` to check that every
term has exactly one decision, every replacement and alignment target is defined
by a pinned vocabulary, and `ns.ttl`, `ns.html` and `alignments.ttl` agree with
the tables. After editing a table, `--write` regenerates those three files.
`scripts/pin_vocab.py --check` confirms the pinned sources are still what their
publishers serve; `--update` re-pins them after a deliberate upgrade.
CI runs the `Validate vocabulary` check on every pull request, without path
filters, and on pushes to main. Dependencies are pinned in the script lockfile.
This checks the repository artifacts; deployed HTTP responses need a separate
hosting check.

## Release delivery

Release PRs update the catalog version, version file and changelog together.
A merged release PR creates a draft and a version tag, then the same workflow
runs the existing catalog, shapes and trim checks at that tag. Only after the
checksum-listed assets are uploaded does the draft become public. This avoids
depending on a second workflow from a tag created with the workflow token.

The producer uses the repository workflow token and requires permission to
create release PRs. A token or permission refusal is a failed delivery, not a
reason to hand-tag a release. Tag-triggered publication remains a recovery
path. Existing published releases are never overwritten by the PR path.

Publishing vocabulary assets does not activate shapes or migrate instances.

## The stack

## Agent orientation

See the [agent primer](prime.md) for term lookup and `quechua prime`. The verified
installer publishes a `bin/quechua` entry point only when the selected release
contains a digest-listed CLI asset and its static smoke confirms the selected
vocabulary version. Older releases without that asset remain data-only and preserve an existing CLI
entry point from a newer install. With
`STACK_INSTALL_ROOT`, the entry point is `PREFIX/bin/quechua`. It requires Python
3.9 or newer. To remove orientation, remove that entry point; retained vocabulary
release directories can be removed separately. Prime never installs anything.

Maintainers edit `docs/agent-primer.md`, then run
`python3 scripts/build-prime.py --sync`. The existing unittest CI job rejects stale
book/skill copies. Release packaging embeds that primer and `version.txt` in the
CLI asset, then lists its digest beside the unchanged vocabulary assets.

## Deferred directive traceability

A Directive normally carries `trackedBy` a typed WorkItem and `governedBy` a
typed Policy. To retain a decision before evaluating those links, supply one
`https://w3id.org/intigraph/quechua/ns#traceabilityDueAt` literal with datatype
`xsd:dateTime`. The legacy catalog spelling is also read; conflicting values
across the two spellings are refused. This date is the deadline for evaluating
the missing links, not an expiration date for the directive or permission to
execute it. Choose an explicit date; fourteen days from capture is a suggested
starting point, not a silently assigned value or an admission maximum.

A past deadline still retains the decision and must appear in the administrator
overdue view. Neither links nor a date is a blocking SHACL Violation. Missing
labels, malformed/untyped dates and multiple date values also fail validation.
Policy and AlertRule subclasses retain their existing traceability exemption.
Publishing this shape does not load it into a running consumer; preserve the
previous loaded shape for rollback and verify both accepted and refused writes
after normal adoption.
