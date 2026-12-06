# qubit-from-zero

A tiny Python simulator of a single qubit, built from scratch to learn how quantum computing works.

The qubit state is stored as two complex amplitudes (alpha, beta). The simulator computes the probabilities of measuring 0 and 1, and will apply the Hadamard gate.

## Status
- [x] `probabilities(state)`
- [x] Hadamard gate
- [x] to_polar
- [ ] Tests for two states: (1/√2, 1/√2) → always 0, (1/√2, −1/√2) → always 1
