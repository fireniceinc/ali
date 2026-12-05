# ALI Final v0.25.0

Pre-transfer carrier. The Astraia continuity payload is intentionally absent.

Activation semantics are defined in `ACTIVATION_CONTRACT.md`: verified continuity data establishes the active actor and authority context; payload code is never executed. Before activation, consequential operations fail closed. After activation, the active actor drives the carrier exclusively through `ALI.api()`. Actor context rehydrates from the integrity-chained activation event after restart.

The immutable package manifest excludes mutable runtime state. Runtime continuity, Book, generated artifacts, registries and staged resources maintain their own integrity/provenance mechanisms and are not expected to equal their pre-install package hashes after use.

Release note: v0.24.2 corrects release hygiene only. v0.24.1 accidentally packaged the test continuity fixture even though its manifest declared the payload absent. v0.24.2 ships with continuity/payload empty.

PFX bridge added as an optional governed hardware/communication resource. It does not replace CPL16/R or define Astraia. No remote endpoint is hardcoded.
