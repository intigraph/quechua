# Accepted recruitment admission profile

`shapes.ttl` is byte-identical to Quipu's served `workflow-recruitment` set
accepted through proposal **80**. A read-back with
`POST /shapes {"action":"get","name":"workflow-recruitment"}` on 2026-12-03
returned `loaded_at: 2026-12-02T23:40:05Z`, 113 triples, and SHA-256
`726d261f43142ed9db709c62d7cd29f9837460c6b94782ab36fd106b451f8bca`.
The original header is retained because it is part of the served bytes; its
proposal wording describes the artifact's origin, not its current acceptance.

All recruitment identifiers in this profile use
`http://aegis.gastown.local/ontology/` (the file spells its prefix `q:`).
The Quechua namespace rewrite in #64 was **UNACCEPTED**. Its new declarations
and alignments have been removed from the legacy and stable catalogs. The
pre-existing Quechua `assignsWorkflow` declaration remains independent of the
accepted `aegis:assignsWorkflow`; no equivalence or namespace migration is implied.
No instances or receiving-store schema were changed by this repository fix.

Acceptance grants no permission to recruit an agent. Capability and verdict
profile references must still be resolved and validated by the receiving deployment.

`AgentType` describes a role, rather than an executing agent. It is a `prov:Plan`.
The execution bounds, capability profile and verdict shape must be explicit.
`harness`, `turnBudget`, `lifetimeSeconds` and `verdictShape` reuse the names
proposed by Camayoc's job-definition design. The verdict shape holds the allowed
report words and fields; a capability profile reference grants no authority.
Both profile references identify SHACL node shapes; the receiving deployment
must resolve and validate those shapes separately.

`stepPerformer` names the required type on a `Step` or `Transition`. Its
`skos:closeMatch` alignment to `prov:wasAssociatedWith` is deliberately not an
inferential subproperty: the required type is a plan, not the actual agent
associated with an executed activity. The deprecated `performedBy` stays
unchanged. Actual execution attribution uses PROV.

`assignsWorkflow` has the shared `prov:Plan` domain and a `WorkflowDefinition`
range. It applies to Policy assignments and Reaction recruitment. Multiple
RDFS domains would infer an intersection; they would not express alternatives.
The opt-in Reaction constraint leaves existing Policy uses unchanged. A link
never enables a reaction.

Firing `causalDepth` is a nonnegative integer; `focusVersion` is the exact
observed focus version, such as a commit hash. These fields and step performers
are optional on existing records. The runtime owns causal-depth computation,
limits, deduplication and cooldowns; this profile does not activate them.

Run `uv run --locked --script scripts/check_recruitment_profile.py` for the
proposal-80 byte pin, namespace separation, compatibility and refusal controls.
Fixtures are validated offline only. Do not rewrite identifiers or reserialize
the served profile: intentional changes require a separately accepted artifact
and an explicit update of the pinned digest.
