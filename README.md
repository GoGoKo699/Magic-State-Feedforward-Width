# Magic-state feedforward width

**How many measurement bits must arrive before the next layer of T gates can start?**

Two phase corrections can each look urgent, yet the controller may need only their parity. If the decisions agree, it can proceed. If they differ, it can undo a phase on the first wire and proceed without knowing which decision was one. A final Clifford correction finishes the job once the full record arrives.

The surprising part is that **removing a T gate can increase the number of urgent bits**.

| Same two pending bits and intervening Clifford | Minimum early message | Bits |
| --- | --- | ---: |
| T on both outputs | Whether the bits differ | 1 |
| T on only the first output | Both bits | 2 |
| No T gates | Nothing | 0 |

The [worked circuit](learning/bridge.md) takes the two input Z generators to $`XX`$ and $`YY`$. The joint byproduct exchanges two basis states with a phase. It commutes with the two T gates together. Removing one breaks that symmetry.

## Exact width and error cost

Take $`n`$ pending powers of $`S=T^2`$, a fixed Clifford circuit, and T gates on $`q`$ specified outputs. An early classical message selects a Clifford before the circuit. Afterward, the entire record may select a final Clifford. No auxiliary qubits or extra measurements are allowed.

Let $`m`$ count the bits that would each need early resolution if all other bits were known. Let $`B`$ be the minimum number of early bits for exact action on every branch. The [parity compiler](science/compiler.md) computes $`B`$ and gives the required message and corrections. The sharp bounds are

```math
m-\min\{\lfloor m/2\rfloor,\lfloor q/2\rfloor\}
\ \le\ B\ \le\ m .
```

For a full T layer this allows a factor of two saving. Uniformly random large Clifford circuits rarely admit any saving. The circuit structure matters.

**What if a bit is missing?** With uniform records, sending one bit less than the optimum forces at least **13.57% mean entanglement infidelity**. A one-qubit circuit attains this limit. The [proof](science/robustness.md) gives a sharp trace overlap bound and applies to partial T layers as well.

## Run the compiler

Use Python 3.10 or newer with the standard library. From the repository root, try

```bash
python3 feedforward.py XX YY --record 01
python3 feedforward.py XX YY --marked 10
python3 feedforward.py XX YY --known 11
```

The first command shows the one-bit message and the early and late operations. The second removes the T gate on wire 2. The third checks whether knowing the parity of both inputs is enough. The [usage and verification guide](verification/README.md) explains the signs, bit order and output.

```bash
python3 verification/check_feedforward.py
python3 verification/check_gap.py
python3 verification/check_deadline.py
```

## Read the results

- [Scientific account](science/README.md) explains the model, proofs and construction.
- [Learning guide](learning/README.md) follows the two-wire circuit and its prerequisites.
- [Research context](references/README.md) compares Clifford frames, delayed corrections and joint decoding.

The result measures classical information due at a deadline. A shorter message saves time only when the right parities can be decoded and used early enough. The [deadline test and experiment](science/deadline.md) separate that question from message length. No hardware speedup is claimed.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
