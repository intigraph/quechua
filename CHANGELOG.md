# Changelog

All notable changes to the Quechua vocabulary. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions are
[semantic](https://semver.org/) as they apply to a vocabulary: a removed or
renamed term is a MAJOR change, an added term is MINOR, and a label or
documentation fix is PATCH.

`ns.ttl` declares its own version (`owl:versionInfo` on
`<https://scbrown.github.io/quechua/ns>`). CI refuses a version with no section
here, and each release publishes that section as its notes.

## [0.22.0](https://github.com/intigraph/quechua/compare/v0.21.0...v0.22.0) (2027-01-02)


### Features

* **profiles:** validate sourced instruction fragments ([#78](https://github.com/intigraph/quechua/issues/78)) ([473a5f2](https://github.com/intigraph/quechua/commit/473a5f211a042dca004b950339b68c0f1519432c))

## [0.21.0](https://github.com/intigraph/quechua/compare/v0.20.0...v0.21.0) (2026-12-31)


### Features

* **lemma:** publish the shared lemma admission profile ([3d57d79](https://github.com/intigraph/quechua/commit/3d57d7943ce8a8891e67f5d4f5fbf24680af2f67))

## [0.20.0](https://github.com/intigraph/quechua/compare/v0.19.1...v0.20.0) (2026-12-31)


### Features

* **profiles:** describe software requirements and installed copies ([#82](https://github.com/intigraph/quechua/issues/82)) ([589843f](https://github.com/intigraph/quechua/commit/589843f08dbcb7e7c9eb9e6d1085429541e0d983))

## [0.19.1](https://github.com/intigraph/quechua/compare/v0.19.0...v0.19.1) (2026-12-24)


### Bug Fixes

* **pendant:** publish no aliases and no operational directive ([#75](https://github.com/intigraph/quechua/issues/75)) ([66b25d1](https://github.com/intigraph/quechua/commit/66b25d10365b415a8c07e472d36de04f3553ca26))

## [0.19.0](https://github.com/intigraph/quechua/compare/v0.18.1...v0.19.0) (2026-12-24)


### Features

* **vocabulary:** add shared lemma terms ([#73](https://github.com/intigraph/quechua/issues/73)) ([e5ac6c6](https://github.com/intigraph/quechua/commit/e5ac6c6c36f472fd196fa0ebb0684a2322aad6c0))

## [0.18.1](https://github.com/intigraph/quechua/compare/v0.18.0...v0.18.1) (2026-12-03)


### Bug Fixes

* **knowledge:** refresh the README source witness ([#70](https://github.com/intigraph/quechua/issues/70)) ([75fd983](https://github.com/intigraph/quechua/commit/75fd9837da3e125514d0a3a6f58428887659a9f9))

## [0.18.0](https://github.com/intigraph/quechua/compare/v0.17.1...v0.18.0) (2026-12-03)


### Features

* **shapes:** admit published workflow definitions and runs ([#68](https://github.com/intigraph/quechua/issues/68)) ([9e142c0](https://github.com/intigraph/quechua/commit/9e142c06ea464e9fd145e6d77951915e890f94f2))

## [0.17.1](https://github.com/intigraph/quechua/compare/v0.17.0...v0.17.1) (2026-12-03)


### Bug Fixes

* **recruitment:** preserve accepted proposal 80 profile bytes ([#66](https://github.com/intigraph/quechua/issues/66)) ([065210b](https://github.com/intigraph/quechua/commit/065210bbc816b8f890cdb6739ee9b49579540ee8))

## [0.17.0](https://github.com/intigraph/quechua/compare/v0.16.0...v0.17.0) (2026-12-02)


### Features

* **recruitment:** propose governed agent type vocabulary ([#64](https://github.com/intigraph/quechua/issues/64)) ([a4ccf06](https://github.com/intigraph/quechua/commit/a4ccf062ec011f4bd78dd1b9d5afe502268edaf8))

## [Unreleased]

### Fixed

- Recruitment profile now preserves the exact served proposal-80 bytes and
  `aegis:` identifiers, guarded by a pinned SHA-256 in CI. Remove the unaccepted
  Quechua recruitment declarations and alignments from both catalogs; preserve
  the pre-existing Quechua `assignsWorkflow` declaration.

### Added

- Exact accepted recruitment admission profile; loading definitions grants no runtime authority.

## [0.16.0](https://github.com/intigraph/quechua/compare/v0.15.1...v0.16.0) (2026-11-29)


### Features

* **capability:** publish exact admission profile for proposal 68 ([09080a2](https://github.com/intigraph/quechua/commit/09080a24815c65e5ab81bff252ba8e93cd078460))
* **capability:** publish exact admission profile with drift checks ([e9e1422](https://github.com/intigraph/quechua/commit/e9e14225ee3de754c9b110e9814cd580f1d85c6d))

## [0.15.1](https://github.com/intigraph/quechua/compare/v0.15.0...v0.15.1) (2026-11-29)


### Bug Fixes

* **capability:** admit write-path triples on calls, split callRejectionReason, refuse non-core SHACL ([1178233](https://github.com/intigraph/quechua/commit/117823383822a6a1d409f687c595cebc2c9bda15))
* **capability:** admit write-path triples on calls, split callRejectionReason, refuse non-core SHACL ([d1fcf8f](https://github.com/intigraph/quechua/commit/d1fcf8f5e8995476f4be27a109a7e15cc4375df6))

## [0.15.0](https://github.com/intigraph/quechua/compare/v0.14.0...v0.15.0) (2026-11-28)


### Features

* **feedback:** add closed grouped feedback profile ([7235694](https://github.com/intigraph/quechua/commit/72356945989be86c79f089d3464f3756c7636093))
* **feedback:** add closed grouped feedback profile ([40f66a5](https://github.com/intigraph/quechua/commit/40f66a56998d80a914a744ed886b410a5a4d3bd1))

## [0.14.0](https://github.com/intigraph/quechua/compare/v0.13.0...v0.14.0) (2026-11-27)


### Features

* **capability:** commands, calls, binds and receipts vocabulary and shapes v0 ([#55](https://github.com/intigraph/quechua/issues/55)) ([37c99d4](https://github.com/intigraph/quechua/commit/37c99d41c47c03e5ed5f3ee6b77c5e8c0e8bf813))


### Bug Fixes

* **share:** surface the failing tool's stderr when a publish command fails ([#53](https://github.com/intigraph/quechua/issues/53)) ([83a34da](https://github.com/intigraph/quechua/commit/83a34dab445d8ab07707826cc00366a971a9a30a))

## [0.13.0](https://github.com/intigraph/quechua/compare/v0.12.3...v0.13.0) (2026-11-14)


### Features

* **directives:** retain decisions with traceability deadlines ([#51](https://github.com/intigraph/quechua/issues/51)) ([afd03bc](https://github.com/intigraph/quechua/commit/afd03bca87d667f7b7367a9faf3dfbfd946911a3))

## [0.12.3](https://github.com/intigraph/quechua/compare/v0.12.2...v0.12.3) (2026-11-06)


### Bug Fixes

* **cli:** report Quechua version without a subcommand ([#48](https://github.com/intigraph/quechua/issues/48)) ([a84334f](https://github.com/intigraph/quechua/commit/a84334ffcab176681a56cc39c17fb1d36f08ae69))

## [0.12.2](https://github.com/intigraph/quechua/compare/v0.12.1...v0.12.2) (2026-11-05)


### Bug Fixes

* cite indexed stable namespace heading ([#45](https://github.com/intigraph/quechua/issues/45)) ([9dc77eb](https://github.com/intigraph/quechua/commit/9dc77eb1374f5e34d5bf6f6dfe07b5a4b328d21f))
* mark the registered namespace decision active ([#47](https://github.com/intigraph/quechua/issues/47)) ([897543d](https://github.com/intigraph/quechua/commit/897543d03d3dd57719175366f68d0d2b90d14d58))

## [0.12.1](https://github.com/intigraph/quechua/compare/v0.12.0...v0.12.1) (2026-11-05)


### Bug Fixes

* refresh reviewed witnesses after provider adoption ([#42](https://github.com/intigraph/quechua/issues/42)) ([a227ead](https://github.com/intigraph/quechua/commit/a227ead01509ba211bfec4d8712577a11a36b345))

## [0.12.0](https://github.com/intigraph/quechua/compare/v0.11.1...v0.12.0) (2026-11-04)


### Features

* **share:** publish pendant entities under w3id.org/intigraph names ([#39](https://github.com/intigraph/quechua/issues/39)) ([182f16c](https://github.com/intigraph/quechua/commit/182f16cb04791f8ee1b919422e4939ecdf9b5040))

## [0.11.1](https://github.com/intigraph/quechua/compare/v0.11.0...v0.11.1) (2026-11-01)


### Bug Fixes

* **share:** admit tracked agent-file aliases and export the policy catalogue ([#37](https://github.com/intigraph/quechua/issues/37)) ([55e15b2](https://github.com/intigraph/quechua/commit/55e15b2ea39680309d9e21b6385fe98c28656d76))

## [0.11.0](https://github.com/intigraph/quechua/compare/v0.10.1...v0.11.0) (2026-10-29)


### Features

* **profiles:** explicit quechua:ScheduledJob marker for scheduled-job declarations (aegis-6vf.2) ([#33](https://github.com/intigraph/quechua/issues/33)) ([5f562b9](https://github.com/intigraph/quechua/commit/5f562b93c475a8fe035daeba456f7de4dbef7a06))
* quechua prime per the stack prime contract (aegis-km3g.8) ([#30](https://github.com/intigraph/quechua/issues/30)) ([e2d0426](https://github.com/intigraph/quechua/commit/e2d0426fce049ee1ce32cbf07dcdb3a8252a87d0))

## [0.10.1](https://github.com/intigraph/quechua/compare/v0.10.0...v0.10.1) (2026-10-23)


### Bug Fixes

* **namespace:** align additive Quechua catalog with registered Intigraph IRIs ([#28](https://github.com/intigraph/quechua/issues/28)) ([780dab7](https://github.com/intigraph/quechua/commit/780dab73ece6210620178ae5a99c2976966c17f6))

## [0.10.0](https://github.com/scbrown/quechua/compare/v0.9.0...v0.10.0) (2026-10-23)


### Features

* ship repository-owned pointer pendants ([#20](https://github.com/scbrown/quechua/issues/20)) ([3ffd2b8](https://github.com/scbrown/quechua/commit/3ffd2b82d4feed39e3800447d401054073524d34))

## [0.9.0](https://github.com/scbrown/quechua/compare/v0.8.0...v0.9.0) (2026-10-21)


### Features

* add verified one-line install and concise stack guide ([#21](https://github.com/scbrown/quechua/issues/21)) ([59279cc](https://github.com/scbrown/quechua/commit/59279cc2c36fcb54ff296db15e6bc31eb700c5ca))
* **scheduled-jobs:** admit weekly local-time declarations ([#23](https://github.com/scbrown/quechua/issues/23)) ([99d813c](https://github.com/scbrown/quechua/commit/99d813ce5038a7f2070955e30e57095a7651edf1))

## [0.8.0](https://github.com/scbrown/quechua/compare/v0.7.0...v0.8.0) (2026-10-17)


### Features

* add candidate stable namespace representations ([#16](https://github.com/scbrown/quechua/issues/16)) ([04071d1](https://github.com/scbrown/quechua/commit/04071d1b4340692d0b33ed5aca856dd3b994efce))
* **catalog:** scope DCAT query requirements to explicit profiles (aegis-mda) ([#19](https://github.com/scbrown/quechua/issues/19)) ([41a1c2e](https://github.com/scbrown/quechua/commit/41a1c2e05359c3b9cfb0091e6daf469604acc293))


### Bug Fixes

* synchronize candidate namespace release versions ([#18](https://github.com/scbrown/quechua/issues/18)) ([66d803e](https://github.com/scbrown/quechua/commit/66d803ec0c5b108ab5166e460ca5fe5390699661))

## [0.7.0](https://github.com/scbrown/quechua/compare/v0.6.1...v0.7.0) (2026-10-15)


### Features

* **governance:** add complete explicit profile and boundary controls ([#13](https://github.com/scbrown/quechua/issues/13)) ([4578cce](https://github.com/scbrown/quechua/commit/4578cce6e1ed76de64ad28a7cb8f465319495b62))

## [0.6.1](https://github.com/scbrown/quechua/compare/v0.6.0...v0.6.1) (2026-10-11)


### Bug Fixes

* **release:** publish versioned profiles through release PRs ([#11](https://github.com/scbrown/quechua/issues/11)) ([eea34c3](https://github.com/scbrown/quechua/commit/eea34c39a737a3bcc42065573b75351af4b830b0))

## [Unreleased]

## [0.6.0] - 2026-10-08

### Added

- Universal governance profiles for `schema:Action` and `sosa:Observation`,
  separate from tracker mechanics and specialized consumption records.
- Explicit public-type constraints and omission controls for Steps and
  UsageRecords. Plain Actions and observations do not acquire specialized
  trajectory or token requirements.

### Changed

- Retain `Step` and `UsageRecord` as governed specializations of the public
  classes, with subclass alignments. Producers must assert both types; the
  specialized shapes require the public type explicitly. These two terms are
  no longer deprecated. Other compatibility targets remain unchanged.
- The catalog keeps all 446 declarations: 187 kept, 79 public replacements,
  and 180 homelab-specific terms. No instance identifiers move.

Activating the new shapes requires records to carry the explicit public types.
Publication does not load shapes or migrate existing stores. Subclass axioms
alone are not a substitute for the required type assertions.

## [0.5.0] - 2026-10-07

Quechua becomes a thin profile over public vocabularies. It keeps only the
terms that no public vocabulary covers, and every other term points at the one
to use. No term is removed, so every published IRI still resolves.

### Added

- `alignments.ttl`: the nearest public parent or match for each kept term
  (`rdfs:subClassOf`, `rdfs:subPropertyOf`, `skos:closeMatch`). It is a separate
  file because subclass axioms are inferential, so loading them is opt-in. It is
  also published as a release asset.
- `trim/classes.tsv` and `trim/properties.tsv`: one decision per term (KEEP,
  DROP or INFRA), with the target and a reason.
- `vocab/`: pinned term lists for schema.org 30.1, PROV-O, ODRL 2.2, SOSA,
  DCAT 3, SKOS, ORG, OWL-Time, DCMI Terms, Activity Streams, the VC data model
  and RDF Calendar, with each source's URL and sha256. `scripts/pin_vocab.py`
  regenerates and checks them.
- `scripts/trim.py`: applies the tables and validates them, with 14 failure
  controls. CI and the release lane run it.

### Deprecated

- 81 terms that a public term covers (43 classes, 38 properties). Each one is
  marked `owl:deprecated true` and names its replacement with
  `dcterms:isReplacedBy`. Examples: `WorkItem` is replaced by `schema:Action`,
  `Observation` by `sosa:Observation`, `Policy` by `odrl:Policy`, `Person` by
  `schema:Person`, and `name` by `schema:name`.
- 180 homelab- or tool-specific terms (53 classes, 127 properties), such as
  hosts, containers, services, routes, crew traits and file inventories. They
  are deprecated with a comment and have no public replacement.

### Kept

- 185 terms (40 classes, 145 properties): governance and trust, decisions and
  precedents, version-control revisions, blockers and their resolution, golden paths and trajectories,
  failure knowledge, workflow runs and transitions, and requirements with
  their tolerances and metrics.

The shapes still target the deprecated classes in this release. They are
retargeted at the replacement classes in the next one.

## [0.4.0] - 2026-10-06

### Added

- `shapes/ontology.shapes.ttl`: 104 shapes and 29 subclass axioms for the
  general knowledge graph (infrastructure, code and repositories, documents
  and media collections, failure knowledge, directives and policies). As with
  the other files, they are the shapes a live store enforces with only the
  namespace renamed; shapes that depend on crew and personal terms not yet in
  the catalog are omitted.
- Twenty catalog terms those shapes use: the classes `CLITool`, `Container`,
  `FileCollection`, `GitRepository`, `IncidentClass`, `Procedure` and `Repo`,
  and the properties `byteCount`, `extensionCounts`, `fileCount`,
  `governedBy`, `hasExtension`, `heldOn`, `inExport`, `newestMtime`,
  `parentCollection`, `relativePath`, `result`, `trackedBy` and `verifiedAt`.
- A conforming ontology example and eleven invalid variants of it.

## [0.3.0] - 2026-10-06

### Added

- `shapes/camayoc.shapes.ttl`: Decision, Verification, ExecutionPath,
  NonFunctionalRequirement, Metric and its derivation, the golden-path records
  (Trajectory, Step, GoldenPath, PathOmission, PathPromotion), Session,
  UsageRecord, review ages and IRI-valued ownership. As with the work-item
  shapes, they are the shapes a live store enforces with only the namespace
  renamed.
- A conforming camayoc example and fifteen invalid variants of it.
- Releases publish every shapes file as `quechua-<name>-shapes-vX.Y.Z.ttl`.

## [0.2.0] - 2026-10-06

### Added

- The first published SHACL shapes, `shapes/work-item.shapes.ttl`: the
  WorkItem, WorkItemScope, Blocker and Observation shapes for projecting an
  issue tracker into RDF. They are the shapes a live store enforces, with only
  the namespace renamed.
- The `inWorkflowRun` property, which the WorkItem shape uses.
- `scripts/check_shapes.py`: every Quechua term a shape uses must be declared
  in `ns.ttl`; a conforming example must validate, and eleven invalid examples
  must each fail on the constraint they break.
- Releases also publish `quechua-work-item-shapes-vX.Y.Z.ttl`.

## [0.1.0] - 2026-10-01

### Added

- The first versioned release of the public declaration catalog: every class
  and property the aegis ontology and its SHACL shapes use, under
  `https://scbrown.github.io/quechua/ns#`, each with its local-name label.
- The reaction and rule-case vocabulary.
- An ontology header in `ns.ttl` carrying `owl:versionInfo`, so a consumer can
  read which release it loaded.
- Tagged releases: `quechua-ns-vX.Y.Z.ttl` and `SHA256SUMS.txt`, so consumers
  pin a digest instead of the moving Pages copy.

[Unreleased]: https://github.com/scbrown/quechua/compare/v0.6.0...HEAD
[0.6.0]: https://github.com/scbrown/quechua/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/scbrown/quechua/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/scbrown/quechua/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/scbrown/quechua/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/scbrown/quechua/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/scbrown/quechua/releases/tag/v0.1.0
