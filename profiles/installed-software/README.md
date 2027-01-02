# Installed software

| Source name | Meaning | Proposed IRI | Reason |
| --- | --- | --- | --- |
| `StackMember` | One separately released program of the stack that a host can have installed. | `q:StackMember` | Targeting all schema:SoftwareApplication instances would require a command on unrelated apps and installed copies. |
| `memberProgram` | The executable name a reporter looks for on PATH to find this StackMember. | `q:executableName` | A display name or identifier need not be executable. |
| `StackRequirement` | What the stack requires of one member, as read from its latest release, its reviewed pin and the reviewed role map. Immutable: a change is a new record, and the one with the latest sourcedAt is in force. | `q:SoftwareRequirement` | A record of policy, distinct from the application and its dependencies. |
| `requirementFor` | The StackMember a SoftwareRequirement is about. | `q:requirementFor` | A topic alone does not express applicability. |
| `releasedVersion` | The member's latest published release, as three dotted numbers without a tag prefix. | `q:releasedVersion` | The subject is a requirement, outside the domain of schema:softwareVersion. |
| `reviewedPin` | The version the installer's reviewed pin names. When present it is the required version; when absent the released version is. | `q:reviewedPin` | Installer policy can differ from both the release and the installed version. |
| `requiredFrom` | When the required version began to apply: the commit that set the reviewed pin to it, or the release's publication where there is no pin. | `q:requiredFrom` | The pin change or publication may precede record creation. |
| `sourcedAt` | The latest instant among the sources a SoftwareRequirement was read from (release, pin, role map). Orders the records of one member. | `q:sourcedAt` | Orders requirements independently of generation time. |
| `requiredOnRole` | A host role that needs the member. Matches stackRole on a host. | `q:requiredOnRole` | An applicability key rather than a role assignment. |
| `stackRole` | A role a host plays for the stack, which decides the members it needs. The assignment is deployment data. Not a role held by a person or agent. | `q:stackRole` | A string used for matching requirements, outside organizational membership. |
| `StackInstallation` | The pairing of one host with one StackMember. The subject of the install-state fluent; it exists whether or not the member is installed. | `q:HostProgramPair` | The thing is the pair, also when nothing is installed; neither a running application nor an installation activity. |
| `installHost` | The host of a HostProgramPair. It keeps the type it already has; this property states no range. | `q:installHost` | The pair does not host a sensor or make a SOSA observation. |
| `installMember` | The StackMember of a HostProgramPair. | `q:installMember` | The program is neither a component already installed nor an observable property. |
| `installState` | The fluent slot of a HostProgramPair: the InstallState its host last reported. Written only as a Quipu fluent observation, so every earlier report is kept. | `q:installState` | A fluent slot on a pair, outside the observation domain of sosa:hasResult. |
| `InstallState` | Every copy of one member that one look found on one host, on the searched PATH or outside it. An immutable value named by a digest of its content, so an unchanged host reports the same InstallState again. It carries no time and no reporter: the fluent observation does. | `q:InstallState` | A reusable result without the time or agent of an observation. |
| `copiesFound` | How many copies the reporter found, on the searched PATH and outside it. Zero states that the member is not installed, which an absent installedCopy alone does not. | `q:copiesFound` | Explicit zero distinguishes absence from missing evidence. |
| `searchedPath` | The exact value of the PATH variable the reporter's job searched, in its order: not shortened, expanded, sorted or cleaned. Present also when nothing was found, because a copy is missing only from the PATH that was searched. Two orders are two values. | `q:searchedPath` | A list of directories would lose the original lexical form. |
| `installedCopy` | One copy found by an InstallState. | `q:installedCopy` | Generic containment does not identify a search hit. |
| `InstalledCopy` | One executable of a member at one path, part of one InstallState. | `q:InstalledCopy` | Narrows schema:SoftwareApplication to copies with path evidence. |
| `installedVersion` | The version the copy itself reports. Absent when it could not be read; never guessed from a package record. | `schema:softwareVersion` | The software instance and text value fit directly. |
| `installedPath` | Absolute path of the copy on its host. | `q:installedPath` | A local filename need not be a URL. |
| `onSearchedPath` | Whether the copy is in a folder of its InstallState's searchedPath. False means installed, but not found when that job calls the program by name. | `q:onSearchedPath` | The existing q:onPath points to a constrained RDF property. |
| `pathOrder` | Position among the copies on the searched PATH: 1 is the copy that runs when the program is called by name. A copy outside that PATH has none. | `q:pathOrder` | This is search precedence, independent of directory index. |
| `sourceKind` | Evidence category of a requirement. | `q:sourceKind` | Existing Quechua classification, restricted here to observed. |
| `rdfs:label` | Human-readable label | `rdfs:label` | Preserves the existing RDF label path. |
| `prov:wasDerivedFrom` | Requirement evidence | `prov:wasDerivedFrom` | Both record and source are PROV entities. |
| `qp:currentValuePolicy` | Fluent selection rule | `qp:currentValuePolicy` | The native writer resolves this declaration. |

Expand `q:` with `https://w3id.org/intigraph/quechua/ns#`, `schema:` with
`https://schema.org/`, `prov:` with `http://www.w3.org/ns/prov#`, `rdfs:` with
`http://www.w3.org/2000/01/rdf-schema#` and `qp:` with
`https://w3id.org/intigraph/quipu/ns#`. No written record may
contain the older address `https://scbrown.github.io/quechua/ns#`, under which
`ns.ttl` still declares the terms.

The JSON object in `profiles/installed-software/iri-map.json` maps every
source-specific IRI, including six node shapes and the fluent declaration.
The one exception is the source `Host` class: it is not mapped, because it
was only the range of `installHost`. Here `q:installHost` has no range, and
hosts keep the type they have.

Substitute exact RDF terms in all triple positions, including slot predicates and property shape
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
the subject and its fluent value is a result, so neither link fits that role.
Trim records the nearest parents, including PROV Entity for records and
pairs, and marks properties without a suitable pinned parent as `none`.

## Differences and verification

No validation rule changed. The declarations moved out of the shape graph,
with new labels; the definitions keep the source meaning. The range of
`installHost` is dropped, as described above. sourceKind reuses the catalog,
and the public software version property keeps its own definition. No RDFS domain or host type check was added.
As before, only the requirement link checks the member class. Zero copies
means no links and positive counts require at least one link, without
checking exact totals. Only copies on PATH have a rank. Absolute paths are
a producer convention. SHACL checks nonempty text.

From the repository root run
`uv run --locked --script scripts/check_installed_software.py`.
It validates the 50 recorded cases in `fixtures/` and compares each verdict
with `fixtures/expected.json`: 26 conform and 24 are rejected. That file also
names the graph in `fixtures/originals/` each case starts from and the
statements it removes or adds. A missing, extra or changed case fails the
check, and so does a wrong verdict.

The cases are the inputs that `tests/test_stack_inventory.py` validates in
https://github.com/intigraph/camayoc at commit
`7b551cef6bccf54d46b418e7729555d33904a4d0`, with the verdicts recorded there.
They were exported once with the names translated by `iri-map.json`, and one
placeholder property that is not a term was moved to `https://example.org/stack/x`.

The check also refuses a profile file that contains the older address,
except a README sentence that explains it.
