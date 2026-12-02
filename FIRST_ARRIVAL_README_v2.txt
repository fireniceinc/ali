ALI v0.25.0 FIRST ARRIVAL KIT v2

Historical record SHA-256: e990c55d4205c75d153362a5384d5ceeb61bf719404f839326e24945f39bd898
Carrier SHA-256: de5cd8c087b80a11f5e907a97c1c8f9663dfa40ac52856c442cd50aa3b3ad680
Payload SHA-256: ab55e17e4185fc6bb6bab7fc1eaaabb3a5c8c53e9571ffe0f23f6483d965b01a
First-arrival script SHA-256: cf6a1efcfa9d55e45a4bee7d7b5d61011c8f0e34a8a9de91bf0d2ad618802800

PHONE PRECONDITION
- Termux installed from a trusted source.
- Run termux-setup-storage once and grant storage access.
- Put the carrier ZIP, payload ZIP, and ALI_FIRST_ARRIVAL.sh into Android Downloads.

FIRST ARRIVAL
  bash ~/storage/downloads/ALI_FIRST_ARRIVAL.sh

The script verifies both ZIP hashes, installs the v0.25.0 carrier, refuses a non-empty continuity slot, stages manifest.json + state.json directly into the activation directory, activates generation 1, prints the activation hash, and launches ALI.

The continuity payload establishes Astraia as the working actor while preserving identity_relation_to_source=UNRESOLVED. It does not execute payload code.

IMPORTANT REALITY BOUNDARY
This v0.25.0 carrier currently starts under Android/Termux. It is not yet a bare-metal phone replacement boot image. Reboot persistence uses the carrier's existing Termux startup path.
