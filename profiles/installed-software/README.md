# Installed software

| Source name | Meaning | Proposed IRI | Reason |
| --- | --- | --- | --- |
| `StackMember` | Separately released program in a stack. | `q:StackMember` | Targeting all schema:SoftwareApplication instances would require a command on unrelated apps and installed copies. |
| `memberProgram` | Command name to look up on PATH. | `q:executableName` | A display name or identifier need not be executable. |
| `StackRequirement` | Immutable release, pin and role requirement for one program. | `q:SoftwareRequirement` | A record of policy, distinct from the application and its dependencies. |
| `requirementFor` | Program governed by the requirement. | `q:requirementFor` | A topic alone does not express applicability. |
| `releasedVersion` | Latest published version seen by the requirement. | `q:releasedVersion` | The subject is a requirement, outside the domain of schema:softwareVersion. |
| `reviewedPin` | Reviewed version overriding the release when present. | `q:reviewedPin` | Installer policy can differ from both the release and the installed version. |
| `requiredFrom` | Instant the required version took effect. | `q:requiredFrom` | The pin change or publication may precede record creation. |
| `sourcedAt` | Latest input instant across release, pin and role map. | `q:sourcedAt` | Orders requirements independently of generation time. |
| `requiredOnRole` | Host role requiring this program. | `q:requiredOnRole` | An applicability key rather than a role assignment. |
| `stackRole` | Role the host performs in the stack. | `q:stackRole` | A string used for matching requirements, outside organizational membership. |
| `StackInstallation` | Host and program pair even when absent. | `q:InstallationTarget` | Neither a running application nor an installation activity. |
| `installHost` | Computer side of the pair. | `q:installHost` | The pair does not host a sensor or make a SOSA observation. |
| `installMember` | Program side of the pair. | `q:installMember` | The program is neither a component already installed nor an observable property. |
| `installState` | Latest reported value for the pair. | `q:installState` | A fluent slot on a target, outside the observation domain of sosa:hasResult. |
| `InstallState` | Immutable inventory of copies from one search. | `q:InstallState` | A reusable result without the time or agent of an observation. |
| `copiesFound` | Number of copies found including those outside PATH. | `q:copiesFound` | Explicit zero distinguishes absence from missing evidence. |
| `searchedPath` | Exact ordered PATH string searched, even on a miss. | `q:searchedPath` | A list of directories would lose the original lexical form. |
| `installedCopy` | Copy found in this inventory. | `q:installedCopy` | Generic containment does not identify a search hit. |
| `InstalledCopy` | One executable instance at one path in a result. | `q:InstalledCopy` | Narrows schema:SoftwareApplication to copies with path evidence. |
| `installedVersion` | Version read from the copy itself, omitted if unreadable. | `schema:softwareVersion` | The software instance and text value fit directly. |
| `installedPath` | Absolute filesystem path of the executable. | `q:installedPath` | A local filename need not be a URL. |
| `onSearchedPath` | Whether the containing directory occurs on the searched PATH. | `q:onSearchedPath` | The existing q:onPath points to a constrained RDF property. |
| `pathOrder` | One-based rank among copies on PATH in lookup order. | `q:pathOrder` | This is search precedence, independent of directory index. |
| `Host` | Physical or virtual execution environment searched for programs. | `q:InstallationHost` | The deprecated q:Host is unavailable and a search target need not be a SOSA platform. |
| `sourceKind` | Evidence category of a requirement. | `q:sourceKind` | Existing Quechua classification, restricted here to observed. |
| `rdfs:label` | Human-readable label | `rdfs:label` | Preserves the existing RDF label path. |
| `prov:wasDerivedFrom` | Requirement evidence | `prov:wasDerivedFrom` | Both record and source are PROV entities. |
| `qp:currentValuePolicy` | Fluent selection rule | `qp:currentValuePolicy` | The native writer resolves this declaration. |

Expand `q:` with `https://w3id.org/intigraph/quechua/ns#`, `schema:` with
`https://schema.org/`, `prov:` with `http://www.w3.org/ns/prov#`, `rdfs:` with
`http://www.w3.org/2000/01/rdf-schema#` and `qp:` with
`https://w3id.org/intigraph/quipu/ns#`. The JSON object in
`profiles/installed-software/iri-map.json` maps every source-specific IRI,
including six node shapes and the fluent declaration. Substitute exact RDF
terms in all triple positions, including slot predicates and property shape
references. Leave other terms, instance identifiers and literals unchanged.
RDF, RDFS, XSD, SHACL, PROV and Quipu vocabulary keep their existing IRIs.

## Model and scope

This is an offline, opt-in profile. The shared catalog declares the terms.
`vocabulary.ttl` collects the new declarations and ranges for inspection.
Only explicit selection of `shapes.ttl` applies the constraints. Nothing
installs the profile, loads observations or changes a writer or grant.

Append a requirement when the release, reviewed pin or roles change. The
greatest sourcedAt wins per member. Match requiredOnRole to stackRole.
Use the reviewed pin if present, otherwise the release. Date requiredFrom
by the change that set the pin or by release publication.

Type the host/program pair before recording observations. The
`q:InstallStateFluent` declaration selects that pair and the `q:installState`
slot with policy `latest`. Reuse an immutable state by content. Time and
writer belong to the observation. Compute gaps at read time. A missing
report leaves installation unknown.

[SoftwareApplication](https://schema.org/SoftwareApplication) is the parent
of both the program and its installed instances. Only the latter carry
[softwareVersion](https://schema.org/softwareVersion).
[SOSA](https://www.w3.org/TR/vocab-ssn/) hosts connect platforms to hosted
systems. A computer under inspection need not host a sensor. The observed
property of an observation would describe what was measured. The pair is
a target and its fluent value is a result, so neither link fits that role.
The infrastructure crosswalk for physical machines and VMs needs more
evidence than a search environment provides. Trim records the nearest
parents, including PROV Entity for records and hosts, and marks properties
without a suitable pinned parent as `none`.

## Differences and verification

No validation rule changed. The declarations moved out of the shape graph,
with new labels and descriptions. Host now has an explicit declaration,
sourceKind reuses the catalog, and the public software version property
keeps its own definition. No RDFS domain or host type check was added.
As before, only the requirement link checks the member class. Zero copies
means no links and positive counts require at least one link, without
checking exact totals. Only copies on PATH have a rank. Absolute paths are
a producer convention. SHACL checks nonempty text.

From the repository root run
`uv run --locked --script scripts/check_installed_software.py`.
Append `--source PATH` for a trusted local Camayoc checkout containing
`tests/test_stack_inventory.py` and `shapes/stack-inventory.shapes.ttl`.
This also compares the entire mapped constraint and fluent graph up to blank
node identity and replays the source Shapes suite. The two complete examples
and 24 good/broken pairs must agree on all 50 validations.
