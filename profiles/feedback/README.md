# Grouped capability feedback (proposed, opt-in)

This versioned profile proposes a concrete
`https://w3id.org/intigraph/quechua/ns#DesireGroup`, an `rdfs:subClassOf
prov:Entity`. It does not activate any producer, grant access, load live shapes,
or declare a served vocabulary admission. The existing local desire database
remains the feedback source of truth. Schema review, source landing, release
publication and controlled consumer adoption are separate steps.

The closed shape permits only enumerated summary/provenance properties and
ignores only `rdf:type`. Ingestion-generated `prov:wasGeneratedBy` and the
digest-only `rdfs:label` are explicitly constrained, rather than silently
excluded from validation. Extra raw transcript/command/session properties refuse.

Before serialization the proposed producer must use desire-path
`internal/feedback.ScrubGroupFields` for both `feedbackPattern` and
`rejectionReason`. It returns fixed category labels and SHA-256 digests, never
input substrings. Credentials, internal hostnames and absolute home paths must
not reach either field. Raw rejection reasons stay in the existing local store.
Digests preserve correlation but are not anonymization: low-entropy inputs may
be guessed. No new regex secret detector or claim of complete anonymization is
made. Seeded secret/hostname/home-path controls belong at the producer boundary;
length constraints alone cannot implement this contract.

A snapshot has one finite category, digest group identity, positive occurrence
count, typed first/last timestamps, grouping version, observed source kind,
source IRI and work-item IRI links. A rejection requires a bounded reason
fingerprint. The connector must also enforce firstSeen <= lastSeen and explicit
window identity. Other categories need not carry rejection reasons.

The generic episode writer must search/resolve before minting, use a registered
destination and admitted writer, derive structured provenance, and require
conforming outcome/transaction receipt plus exact typed reader read-back. Never
send raw local records just because they fit a length limit. This module changes
neither the main catalogue nor any default profile; consumers explicitly select
the reviewed profile and verify its exact vocabulary before writing instances.
