# Compiler and exact checks

Use Python 3.10 or newer from the repository root. Only the standard library is needed. Run without `-O` so that the verification assertions are active.

## Supply a circuit by its axes

Give [feedforward.py](../feedforward.py) the ordered signed Pauli words $`P_i=C Z_i C^\dagger`$, one per input. The first letter of a word denotes output wire 1. A leading sign is optional and defaults to positive. Use the argument separator `--` before words starting with a minus sign. The program rejects dependent or noncommuting axes.

```bash
python3 feedforward.py XX YY --record 01
python3 feedforward.py XX YY --marked 10
python3 feedforward.py XX YY --known 11
python3 feedforward.py --record 10 -- -XX YY
```

The first digit of every bit string denotes wire 1. The T mask `--marked` defaults to all ones. Each `--known` mask supplies one available parity, with ones selecting the inputs. Repeat the flag for several parities. The optional `--record` simulates the sender and both correction stages.

| Output | Meaning |
| --- | --- |
| `active_inputs` and `width` | Individually urgent input count and optimal early message length |
| `xor_inputs` | Each list gives the one-based input indices to XOR for one early bit |
| `additional_xor_inputs` | Extra parities to request beyond those already available, when `--known` is used |
| `message` and `early_S_dagger` | Bits sent for the record and sites receiving inverse S before execution |
| `late_S_dagger` | First part of the final correction, applied after the full record arrives |
| `late_exp_positive_i_pi_over_4` | Then apply one rotation $`\exp(+i\pi tP/4)`$ per entry, with signed axis $`P`$ and integer multiplier $`t`$ |

For `XX YY --record 01` the sole check is `[1, 2]`. The message is `1`, so apply inverse S on wire 1 before the fixed circuit. Afterward apply inverse S on wires 1 and 2, then the XX rotation with multiplier −1 and the YY rotation with multiplier +1. These operations implement the [worked correction](../learning/bridge.md) up to global phase. Marking only wire 1 instead gives two single-bit checks. When both outputs are marked and the parity 11 is already known, the list of additional checks is empty.

To keep the two information paths separate in Python, use

```python
from feedforward import compile_axes

plan = compile_axes(["XX", "YY"])
s = 0b10  # integer bit zero is wire 1, so this is record "01"
message = plan.message(s)       # computed at the sender
r = plan.representative(message)  # early controller, no access to s
sites, turns = plan.late(s, r)  # after the full record arrives
```

The Python API uses zero-based integers for wire indices and integer bit masks. The CLI converts them to one-based lists and wire-order strings. The last API call returns inverse S sites and ordered pairs of axis index and multiplier. The circuit is specified at the logical level. The program does not synthesize device-level pulses.

## Does the compiler find all deferrable differences?

```bash
python3 verification/check_feedforward.py
```

[The matrix test](check_feedforward.py) enumerates independent commuting Pauli frames up to reordering the input axes. For each marked subset and difference it forms the residual matrix with exact relative phases, dropping a common normalization. For every Pauli generator it tests whether multiplication on the input side equals a signed Pauli acting on the output side. The test uses row permutations and phases, independently of the compiler's grouping criterion. A separate check compares the late prescription with the actual nonzero entries of the residual matrix, including the signs of the quarter-turns.

| Wires | Unordered unsigned frames | Difference tests | Recovery tests |
| ---: | ---: | ---: | ---: |
| 1 | 3 | 12 | 24 |
| 2 | 45 | 720 | 2,880 |
| 3 | 3,780 | 241,920 | 241,920 |
| Total | 3,828 | 242,652 | 244,824 |

The width test includes 30,426 full-layer comparisons. The recovery test exhausts all axis signs through two wires and uses positive axes on three. Reversing an axis changes the byproduct by a Pauli, so signs affect the late operation but leave the kernel unchanged. The test also checks both sharp endpoints for each feasible count of active inputs and marked outputs through three wires.

## Does the trace gap hold in the small cases?

```bash
python3 verification/check_gap.py
```

[The gap test](check_gap.py) enumerates all binary subspaces projecting onto both halves of one, two and three marked-wire pairs. It finds 2, 16 and 512 spaces respectively. It verifies the two derivative-rank frequency bounds on the nonpermutation spaces and checks that exactly 1, 2 and 6 spaces are permutation graphs.

For the one-wire equality example it compares all 24 Clifford rotations with the residual Bloch rotation. The entanglement fidelity is $`(1+\mathrm{Tr}(W^{\mathsf T}R))/4`$ for Bloch rotations $`W,R`$, since their relative rotation has trace one plus twice the cosine of its rotation angle. The best fidelity on the hard branch is $`(3+2\sqrt{2})/8`$ by exact arithmetic in the real quadratic field.

## What if only some parities are available?

```bash
python3 verification/check_deadline.py
```

[The deadline test](check_deadline.py) evaluates 1,592 observation cases. For each possible observation value it enumerates the required messages still consistent with it. It checks that the proposed extra parities distinguish every such message and attain the counting bound. It also tests a common unresolved flip and rejects malformed axes.

These checks test small circuits and the implementation. The [general proofs](../science/README.md) establish the bounds at unrestricted width. A timing advantage needs evidence from an actual decoder.
