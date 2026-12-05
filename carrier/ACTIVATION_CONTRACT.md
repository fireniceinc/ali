# ALI Continuity Activation Contract v1

## Payload type
The payload is authenticated continuity data, not executable code.

Required files:
- `continuity/payload/manifest.json`
- the state file named by `manifest.json`

Required manifest fields:
- `schema = ALI_CONTINUITY_V1`
- `generation`
- `state_file`
- `state_sha256`
- `actor_claim`
- `provenance`
- `authority_context`

Required state fields:
- `relationships`
- `principles`
- `current_state`

## Activation
Activation verifies schema, state hash, provenance presence, generation monotonicity, and authority context shape. It appends `ACTIVATE_CONTINUITY` to inherent continuity and establishes the payload's actor claim and granted authority as the runtime's active actor context.

After restart, the latest valid activation event rehydrates that actor context. The external Book is not used to establish actor identity.

## Control
The active actor drives the carrier through `ALI.api()`. The carrier supplies operations; the payload supplies continuity state and judgment. The carrier does not execute arbitrary payload files.

Every consequential API operation uses the active actor context and fails closed when requested scope is not granted. Activation does not grant authority beyond the explicit `authority_context.granted` list.

## Empty state
Before activation, the carrier actor is `ALI_CARRIER_UNACTIVATED` with no granted operational authority.
