# Order-four estimates for π₂₀₀(S³)

Extract this supplement over the unpacked Pi200-transfer-replay.zip
with SHA-256 79a9eeb52ef737f19c90f29c708aace6d46547c0d842c3257e7643c854c15790.
It includes the earlier seven-test supplement. Allow replacement of the compact log.
From batch_20261215/transfer run

    python3 -B seven.py
    python3 -B bshort.py
    python3 -B bthird.py
    python3 -B bend.py
    python3 -B calibrate.py
    python3 -B jumpinput.py
    python3 -B jumpselect.py
    python3 -B jumpcones.py
    python3 -B jumps.py
    python3 -B jumpflow.py
    python3 -B jumpregion.py

Use the Python standard library and keep assertions enabled.
Only calibrate.py concerns illustrative lower-degree rates.
See jumps.md and bshort.md for the mathematical hypotheses, proof and interpretation.
The jump calculations use exact integer multipliers for replay. Pass --generate
to jumps.py, jumpflow.py or jumpregion.py for optional certificate search
with a C++17 compiler. The raw coefficient checks do not require compiling.
