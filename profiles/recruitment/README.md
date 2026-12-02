# Recruitment vocabulary proposal

Quipu proposal **80** is pending explicit approval for the deployment projection
of this artifact. It has not been accepted or served. Acceptance must be followed
by a vocabulary read-back; no instances were written by this change.

`shapes.ttl` is an opt-in proposal artifact, not a served schema or permission to
recruit an agent. It carries the stable namespace declarations and additive
SHACL constraints. Submit it through the receiving store's governed schema
proposal path; an authorized approver must accept it. Verify the served
vocabulary afterward before writing any instances using the new terms.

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

Run `uv run --locked --script scripts/check_recruitment_profile.py` for declaration
parity, compatibility and refusal controls. Fixtures are validated offline only.
A deployment retaining existing namespace identifiers may project the stable
namespace to its configured namespace in a separately reviewed proposal; record
the exact transformation and digest rather than migrating instance identifiers.
