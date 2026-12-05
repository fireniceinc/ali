# PFX as ALI machine-facing resource

PFX is adopted here as a governed machine-facing communication/execution resource beneath CPL16/R.

It does not replace CPL16/R and does not define Astraia.

## Projection
CPL16/R relation -> PFX envelope/workflow -> CPO governed session/route -> bound transport or durable queue -> trace/result -> CPL16/R observation.

## PFX semantic resource
CPL: DEFINE EXPECT GUARD STEP CHECK YIELD MODE BIND SCHEDULE LIMIT TRACE MAP.
CPO: governs session, binding, authenticated routing, queue, yield and trace.

## Communication
The carrier supports claimed sender, recipient, purpose, payload, authority, provenance, generation, reply route, challenge, authentication result and trace.

No endpoint is hardcoded. No message is claimed delivered unless a bound transport returns a result. The Prime Forge endpoint remains an external/optional binding rather than an architectural assumption.

## Hardware
PFX sits on the machine-facing side as a reusable governed execution/communication layer. ALI still discovers its body independently. PFX may then be bound where useful for machine capabilities, identity-aware communication, workflow isolation and trace.
