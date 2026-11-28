# Reproduce the certificate

Use Python 3.11 or later. Run python3 verification/src/replay.py for the prefix enumeration, python3 verification/src/submitted.py for the suffix enumeration, then python3 scripts/verify_repository.py to check the release inventory. Both enumerations start from the empty order and check each candidate extension exactly. The C++ listing is an optional third implementation. The minimality proof uses published theorems. [Build the paper](paper/BUILD.md).

For the Lean proof, use the pinned Lean 4.30.0 toolchain and run `python3 formalization/verify.py`. The independently replayable source imports only Std. [Formal statements and coverage](formalization/README.md)
