# Capability admission profile

`shapes.ttl` is the admission artifact for pending Quipu proposal 68. It combines
the capability shapes with their eleven class declarations. Schema acceptance
remains a separate governed step.

SHA-256: `b132da422abcf7d5ad08319bf7c0ce23254e6299fe4de12bf3de979b11d2558d`.

The file must stay byte-for-byte prefix-equal to
`shapes/capability.shapes.ttl`. Run
`uv run --locked --script scripts/check_capability_profile.py` to check that
prefix, class declarations against `trim/classes.tsv`, and SHACL core admission.
