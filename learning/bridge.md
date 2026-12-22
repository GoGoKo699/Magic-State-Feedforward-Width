# From a magic-state injection to one early parity

[Learning guide](README.md) · [Milestones](milestones.md) · [Scientific account](../science/README.md)

A measurement tells a controller which correction a logical qubit needs. If a second gate is about to start, how much of that information does the controller need **now**? The answer depends on the gates that come next and the corrections still available at the end.

## One textbook, four entry points

Daniel Gottesman, [*Surviving as a Quantum Computer in a Classical World*](https://www.cs.umd.edu/~dgottesm/QECCbook-2026.pdf), 2026 draft, dated 31 March 2026. These sections supply the building blocks for the project.

| Start with a question | Where to look | What to take forward |
| --- | --- | --- |
| Why does injection leave a correction? | [§13.3.2, Fig. 13.7, pp. 233–234](https://www.cs.umd.edu/~dgottesm/QECCbook-2026.pdf#page=233) | Two measurement outcomes can implement the same desired gate after a branch-dependent Clifford. |
| How long can a correction wait? | [§15.3.2, pp. 289–291](https://www.cs.umd.edu/~dgottesm/QECCbook-2026.pdf#page=289) | Pending Pauli corrections can be tracked through Clifford circuits. A later non-Clifford gate changes the problem. |
| How can we test an entire circuit? | [§§6.1.2–6.1.5, pp. 88–94](https://www.cs.umd.edu/~dgottesm/QECCbook-2026.pdf#page=88) | Clifford conjugation preserves the Pauli group, commutation and independence. |
| How can bits label an operator? | [§§3.4–3.5, pp. 52–60](https://www.cs.umd.edu/~dgottesm/QECCbook-2026.pdf#page=52) | Binary labels encode Pauli products up to phase. Parity checks can identify a coset. |

### Translate the gate convention

Gottesman's $`R_{\pi/8}`$ agrees with $`T`$ up to global phase. In Fig. 13.7 the correcting operation on one branch is $`T X T^\dagger`$, which equals $`X S^\dagger`$ up to phase, with $`S=T^2`$. The letter $`V`$ in that figure denotes the correction. Here $`V`$ denotes the **fixed circuit that follows**.

The [model](../science/model.md) starts after injection. It writes a pending phase on each wire as $`S`$ raised to a bit. This convention works because $`S^\dagger=ZS`$, and any extra Pauli can be moved through the early Clifford and the fixed circuit into a final Clifford. Its identity may be recovered from the full record then.

The fixed circuit first applies a Clifford $`C`$ and then a layer $`D`$ of $`T`$ gates on the marked wires, so $`V=DC`$. One early message chooses a Clifford before $`V`$. A final Clifford may use the full record after $`V`$. No additional measurements, qubits or resource states enter this sequence.

## Work through all four records

Mark both output wires. Let the pending bits be $`a,b`$. Choose $`C`$ so that the two input $`Z`$ operators become $`XX`$ and $`YY`$, respectively. Here $`XX`$ means an $`X`$ on each wire. Apply a Hadamard on wire 1, a CNOT from 1 to 2, then a positive quarter-turn about $`X`$ on each wire. The Hadamard and CNOT produce $`XX`$ and $`ZZ`$. The final rotations preserve $`XX`$ and take each $`Z`$ to minus $`Y`$, so the two signs cancel.

**Why either change alone is urgent.** Up to phase the first pending gate becomes a quarter-turn about $`XX`$. It carries a single-site $`Z`$ to a Pauli with an X or Y factor, which the $`T`$ layer turns into a sum of Paulis. The second pending gate has the same obstruction with $`YY`$. Neither single change can be absorbed by a final Clifford.

**Why both together can wait.** The two rotations commute. Their product is, up to global phase,

$`e^{-i\pi(XX+YY)/4}`$.

The generator vanishes on 00 and 11. On the span of 01 and 10 it acts as twice the exchange matrix. The exponential therefore swaps 01 and 10 with a factor of $`-i`$. The $`T`$ layer gives 01 and 10 the same phase, so the joint correction commutes with that layer and remains a Clifford.

Send the single bit $`a\oplus b`$ and use the following actions. The final column describes the remaining operator **before** the fixed circuit.

| Record | Parity | Early gate | Remainder |
| --- | --- | --- | --- |
| 00 | 0 | Identity | Identity |
| 11 | 0 | Identity | $`S_1 S_2`$ |
| 10 | 1 | $`S_1^\dagger`$ | Identity |
| 01 | 1 | $`S_1^\dagger`$ | $`Z_1 S_1 S_2`$ |

When the record arrives, call the corresponding remainder $`K`$. Apply the inverse of $`V K V^\dagger`$ to finish. Every row gives the desired action on arbitrary inputs, including inputs entangled with a reference. Zero early bits would group 00 with 10, whose relative correction cannot wait. Thus one bit is optimal.

## From the example to the general result

The [compiler](../science/compiler.md) turns this reasoning into binary equations. In the example both output sites see the same two generators with X or Y factors. Their product is $`-ZZ`$, so the permitted differences are 00 and 11. These are exactly the strings of even parity. For a general circuit the compiler solves all such constraints together, and a basis of independent checks tells the controller what to request.

The [robustness proof](../science/robustness.md) quantifies the error forced by merging records from different cosets. The [deadline benchmark](../science/deadline.md) asks a separate question about the decoder. If $`a=u\oplus h`$ and $`b=v\oplus h`$ with $`h`$ arriving late, then $`u\oplus v`$ suffices before $`h`$ is known. This gives the proposed test a reason to look for earlier decisions. It does not establish a hardware speedup.
