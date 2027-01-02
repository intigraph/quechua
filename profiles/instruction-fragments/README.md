# Instruction fragments

Load this directory's `shapes.ttl` as a separate SHACL graph to validate
instruction records. Remove that graph to disable the profile. No other
profile is required. See [example.ttl](example.ttl) for a complete start card.

A document lists its sections with one `q:hasInstructionFragment` link per
section. This specialization of `dcterms:hasPart` lets a writer select just
the instructions, leaving unrelated document parts alone. Every linked node
must be a `q:InstructionFragment`. The shape also checks standalone fragments.
Here `q:` means `https://w3id.org/intigraph/quechua/ns#`.

| Field | Requirement |
| --- | --- |
| `q:scopeKind` | One of `fleet`, `host`, `role`, `agent`, `harness`, in assembly order |
| `q:selector` | Omit for fleet. Otherwise give one nonblank string naming the host, role, agent or harness. |
| `schema:position` | One integer giving the order within a scope |
| `rdf:value` | One nonempty string of at most 40 lines and 4,000 characters, including line endings |
| `prov:wasDerivedFrom` | One or more IRIs linking to the source records |

Use LF or CRLF. A final newline ends the last line without adding an empty
line. The writer checks the **120-line limit for the whole card** after
selecting and ordering the fragments. The shape checks individual fragments.

A fragment states what the card must say and links to the rule behind it.
It does not repeat the text of a process rule. Name the query that retrieves
the current rule so readers can consult it at the source.

The existing writer reads deployment-specific predicates and handles fleet,
role, agent and harness in that order. It still needs a mapping to this
vocabulary, host selection and support for explicit position. The assembled
card replaces the session's role lines and belongs in a marked block of the
instruction file. The writer leaves other blocks alone.

Run `uv run --locked --script scripts/check_instruction_fragments_profile.py`
from the repository root to check the example and refusal messages.
