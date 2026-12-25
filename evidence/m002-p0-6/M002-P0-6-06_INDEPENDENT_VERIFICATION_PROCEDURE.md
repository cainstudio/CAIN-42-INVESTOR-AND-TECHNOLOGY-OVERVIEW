# M002-P0-6-06 Independent Verification Procedure

## Auditor preconditions
- Not author of implementation. No control of producer or witness host. No witness private key. Can retrieve published evidence.

## Automated checks
- SHA-256 manifest verification.
- Signature verification for producer checkpoints and witness acks (public keys only).
- prev_checkpoint_digest/ack chain continuity.
- terminal_seq monotonicity, conflict detection.
- context binding (repo/campaign/execution/protocol).
- freshness comparison (presented vs latest acked).

## Human review
- admin separation evidence (contracts, IAM exports, host ownership).
- key custody ceremony/rotation/revocation records.
- incident/outage handling.
- data exposure review.

## Evidence required
Signed ack ledger, checkpoint submissions, public keys/trust metadata, manifests, verifier source, test logs.
