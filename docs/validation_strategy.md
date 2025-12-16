## Validation Strategy

This project is validated using host-based techniques due to the absence of
QNX hardware and licenses.

Validation includes:
- Parsing QNX-style startup logs
- FastBoot before/after comparison
- Host execution of QNX-compatible C code
- Static verification of startup sequences

The framework is designed to run on real QNX targets without modification.
