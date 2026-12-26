# P09 Authenticated Decision Evidence Standard

## Minimum requirements
1. Documented authority roster (named humans, roles, scopes).
2. Verifiable identity binding.
3. Explicit authority scope (what can/cannot be approved).
4. Versioned decision record (immutable once accepted).
5. Exact decision ID + exact text/selected alternative.
6. UTC timestamp.
7. Signer identity and role.
8. Cryptographic signature verification.
9. Revocation/supersession handling.
10. Immutable evidence preservation + hash manifest.
11. Independent verification procedure.

## Decision lifecycle states
DRAFT -> SUBMITTED -> IDENTITY_VERIFIED -> AUTHORITY_VERIFIED -> SIGNATURE_VERIFIED -> ACCEPTED | REJECTED | REVOKED | SUPERSEDED.

A signature alone does not prove legitimate authority. A role description alone does not prove role occupancy. No ACCEPTED without identity+authority+scope+integrity+decision semantics validated.
