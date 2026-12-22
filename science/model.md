# Which outcomes can share a message?

The next circuit is already compiled. Some phase corrections are still pending. What is the smallest message that lets the circuit proceed if the controller can finish correcting afterward?

## Timing and operations

Use $`n`$ logical data wires with $`T=\mathrm{diag}(1,e^{i\pi/4})`$ and $`S=T^2`$. For a binary record $`s`$ the applied byproduct on the intended input is

```math
S^s=\prod_{i=1}^n S_i^{s_i}.
```

An injection convention giving inverse powers instead yields the same width since $`S^{-1}=ZS`$.

1. Before execution, a $`b`$-bit message $`f(s)`$ selects a Clifford $`A_{f(s)}`$. The encoding may be nonlinear. All $`2^n`$ records must be handled.
2. Run the same fixed circuit $`V=DC`$ on every branch. Here $`C`$ is a known Clifford and $`D=\prod_{j\in J}T_j`$ applies a T gate on each of the marked output wires $`J`$. A full layer marks all wires.
3. After execution, the entire record arrives and selects a final Clifford $`F_s`$. Its delivery is uncharged.

No extra qubits, non-Clifford corrections, intervening measurements or other communication are allowed. These are ideal operations. Width counts bits due at the first deadline. Physical decoding time and later frame-management costs require separate measurements.

Demand the operator identity, up to global phase,

```math
F_s V A_{f(s)} S^s=V
```

on every branch. This includes inputs entangled with a reference. Denote the minimum fixed-length $`b`$ by $`B`$.

## The coset theorem

Define the set of differences that can pass through without an early correction,

```math
H=\{\delta\in\mathbb F_2^n:V S^\delta V^\dagger
\text{ is Clifford}\}.
```

Then $`H`$ is a binary subspace and

```math
B=n-\dim H .
```

**Closure.** Conjugating a Pauli by $`V`$ gives a Clifford. Indeed $`C`$ sends it to a Pauli, and $`T X T^\dagger`$ and $`T Y T^\dagger`$ are single-qubit Cliffords. Multiplying two powers of $`S`$ adds their exponents modulo two up to a Pauli, since $`S^2=Z`$. The same applies to subtraction. This proves closure, and zero is in $`H`$.

**Necessity.** If $`f(s)=f(t)`$, the early gate is identical for both records. Multiply the adjoint of $`V A_{f(s)} S^s V^\dagger=F_s^\dagger`$ by the corresponding identity for $`t`$. The common gate cancels, giving

```math
V S^{t-s}V^\dagger=F_s F_t^\dagger .
```

Thus $`s\oplus t\in H`$. Each message can cover only part or all of one coset. At least $`2^{n-\dim H}`$ distinct messages are necessary. This argument actually permits any common early unitary.

**Construction.** Choose a full-row-rank binary matrix $`R`$ with kernel $`H`$. Send $`R s`$. Find any representative $`r`$ with $`Rr=Rs`$ and apply $`S^{-r}`$ before the fixed circuit. The residual byproduct at the output is $`V S^{s-r}V^\dagger`$, a Clifford by construction. Once $`s`$ arrives, apply its inverse. Only single-wire phase gates are needed early.

The [compiler](compiler.md) computes $`R`$ from the Clifford images of the input Z generators. The [robustness bound](robustness.md) treats errors under the stated early Clifford restriction. The [deadline test](deadline.md) explains when a source of partially decoded parities has enough information to produce the message.
