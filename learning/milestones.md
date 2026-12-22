# Which decisions can wait?

[Learning guide](README.md) · [Textbook bridge](bridge.md) · [Scientific account](../science/README.md)

The first **10 milestones** connect a single injection outcome to a precise deadline for a logical circuit. The next **20** explain why two individually urgent decisions can share a parity, how to find every such saving, and how to test its value. The longer second phase includes both the compiler and the limits on what a shorter message can achieve.

Section numbers refer to Daniel Gottesman's [2026 textbook draft](https://www.cs.umd.edu/~dgottesm/QECCbook-2026.pdf). Each entry links to the project argument that uses those ideas. The dependencies give the reading order.

## Background and preliminaries

### M01 · What does a phase gate change?

The $`T`$ gate multiplies the amplitude of the one state by an eighth root of unity. Two applications give $`S`$, and two applications of $`S`$ give $`Z`$. This explains why [pending phase powers](../science/model.md) can be reduced to bits once Pauli factors are accounted for.

Start here · Gottesman §§6.1, 13.3.2

### M02 · How can a string of operators become a binary label?

For each site record whether its Pauli contains an $`X`$ component and whether it contains a $`Z`$ component. Multiplication becomes binary addition up to a scalar phase. A $`Y`$ has both components, which matters when the [compiler](../science/compiler.md) reads a circuit.

Uses M01 · Gottesman §§3.2, 3.5

### M03 · Why does a commutation sign matter?

Two strings commute if the number of local anticommutations is even. This test survives the removal of global phases. It identifies which [propagated generators](../science/compiler.md) can affect a given output.

Uses M02 · Gottesman §§3.2, 3.5

### M04 · How do we recognize a Clifford?

Conjugating every single-site $`X`$ and $`Z`$ generator suffices to check whether a unitary preserves the Pauli group. The [exact matrix test](../verification/README.md) exploits this finite list even when a circuit's action on arbitrary states looks complicated.

Uses M02–M03 · Gottesman §6.1.2

### M05 · What information survives a Clifford circuit?

Conjugating all input $`Z`$ generators by a Clifford gives independent, commuting Pauli strings. Independence makes the [binary coordinates](../science/compiler.md) of a product unique when the product exists.

Uses M03–M04 · Gottesman §6.1.5

### M06 · How can a correction move through a gate?

A correction $`P`$ before a gate $`U`$ acts after it as $`UPU^\dagger`$. The [textbook bridge](bridge.md) uses this identity to distinguish a pending operation from the inverse that will undo it.

Uses M04 · Gottesman §§6.1, 15.3.2

### M07 · Where does the pending bit come from?

A magic-state injection has different branches selected by a measurement. A phase correction reconciles them. The [model](../science/model.md) starts with those logical branch differences already present and leaves the physical injection gadget outside the circuit being optimized.

Uses M01, M06 · Gottesman §§13.2–13.3

### M08 · Why can a Pauli wait across the next layer?

A Clifford maps a Pauli to a Pauli. A layer of $`T`$ gates then maps that Pauli to a Clifford, which the [final operation](../science/model.md) may undo. A general pending Clifford lacks that guarantee.

Uses M04–M07 · Gottesman §§6.1, 13.3.2, 15.3.2

### M09 · How can a parity describe a whole set of strings?

Two records have the same values for a list of binary checks precisely when their difference lies in the common kernel. This is the [coset language](../science/model.md) for grouping records that may share one early action.

Uses M02 · Gottesman §§3.4, 4.2

### M10 · What exactly must meet the deadline?

A fixed-length classical message selects an early Clifford. The same circuit runs on every branch. Only afterward can a final Clifford use the entire record. The [task](../science/model.md) requires correct action on every input, with no extra wires, measurements or resource states during this sequence.

Uses M05–M09 · Gottesman §§13.3.2, 15.3.2

## Narrative and innovation

### M11 · Can two urgent bits wait together?

In the [worked pair](bridge.md), the propagated generators are $`XX`$ and $`YY`$. Their joint quarter-turn exchanges the two weight-one basis states up to phase. Both receive the same phase from the next layer, so this joint correction can wait.

Uses M05, M08, M10 · Gottesman §6.1

### M12 · What should the early gate do on an odd parity?

Undo the phase on the first wire. For record 10 that removes the pending action. For 01 it leaves the joint correction and a Pauli. Both remainders can be handled by the [late Clifford](bridge.md).

Uses M01, M08, M11 · Gottesman §§13.3.2, 15.3.2

### M13 · Why study differences of records?

When two records select the same early gate, comparing their corrected operations cancels that gate. The [relative action](../science/model.md) must be a Clifford in output coordinates. This necessary test applies to any classical encoding.

Uses M06, M10, M12 · Gottesman §6.1.2

### M14 · Why are the allowed differences linear?

Adding phase exponents modulo two leaves only extra $`Z`$ factors. Their conjugates through the fixed circuit are Cliffords. Thus the [deferrable differences](../science/model.md) form a binary subspace even though the phase gates have order four.

Uses M01, M08, M13 · Gottesman §§3.5, 4.2

### M15 · Why can nonlinear messages do no better?

Each message can cover records from only one coset. Sending the coset label attains this lower bound by undoing a representative before the fixed circuit. Its [minimum width](../science/model.md) is the codimension of the deferrable subspace.

Uses M09, M13–M14 · Gottesman §§3.4, 4.2

### M16 · Which Cliffords can cross a specified layer of T gates?

Mark each output receiving a T gate. A Clifford can pass if it permutes the marked Z generators up to signs. In the [sufficiency argument](../science/compiler.md), matching rotations cancel or double, leaving only Clifford factors.

Uses M04, M08, M14 · Gottesman §6.1

### M17 · Why does an X or Y component obstruct passage?

Test the image of a marked $`Z`$ generator. A local $`X`$ or $`Y`$ on a marked site splits into two Pauli terms under $`T`$ conjugation, and distinct tensor terms cannot cancel. This supplies the [first obstruction](../science/compiler.md).

Uses M02, M04, M16 · Gottesman §§3.2, 6.1.2

### M18 · Why does a long Z string also fail?

The $`Z`$ test alone misses a generator mapped to a product of several $`Z`$ operators. Testing its companion $`X`$ reveals a quarter-turn that spreads a local Pauli. A single factor on an unmarked site also fails because its local label changes. These [obstructions](../science/compiler.md) complete the criterion.

Uses M03, M16–M17 · Gottesman §6.1.2

### M19 · Which input bits affect one output?

Group the indices of propagated generators containing $`X`$ or $`Y`$ at a marked output $`j`$ into a set $`U_j`$. Only selected members of this set enter the product that changes $`Z_j`$. This [local test](../science/compiler.md) identifies the individually urgent inputs.

Uses M03, M05, M18 · Gottesman §§3.5, 6.1.5

### M20 · Why do equal sets single out pairs?

Moving $`Z_j`$ to $`Z_k`$ requires the product $`Z_{j}Z_{k}`$ up to sign. Because that product commutes with all the propagated generators, the two sites have the same input set. A third marked site with that set would receive the same product and fail the [single-site test](../science/compiler.md).

Uses M16–M19 · Gottesman §§3.2, 6.1

### M21 · When can a pair actually exchange positions?

Solve for the unique binary coordinates of the required two-site product. A nonzero choice works locally only if its support lies within the shared input set. The [compiler](../science/compiler.md) forces every other bit in that set to zero in an allowed difference.

Uses M05, M19–M20 · Gottesman §§3.5, 4.2

### M22 · How do local restrictions become a message?

Each surviving pattern ties a set of difference bits together. Join tied inputs in a graph. Send every bit of a component forced to zero in the difference. Otherwise send only the [parities](../science/compiler.md) of each other bit with a chosen root.

Uses M09, M15, M21 · Gottesman §4.2

### M23 · Why can the saving never exceed half the active bits?

Every nonzero local pattern has even weight because its product commutes with the relevant $`Z`$ generator. Thus each free component of active bits contains at least two indices. Each also consumes a distinct pair of marked outputs. These two counts give the [lower bound](../science/compiler.md) even for partial layers.

Uses M03, M21–M22 · Gottesman §§3.2, 4.2

### M24 · Which circuits attain the limits?

For full layers, disjoint copies of the exchange pair realize one early bit per pair. A lone active wire adds one bit. Separate Hadamards make every bit urgent without any saving. These [examples](../science/compiler.md) test both ends of the width interval.

Uses M11–M12, M23 · Gottesman §6.1

### M25 · How often should a random Clifford help?

A saving requires at least one two-site $`Z`$ product whose inverse image is purely $`Z`$ up to sign. Count such labels among nonidentity Paulis and take a union bound over pairs. The [estimate](../science/compiler.md) concerns uniform Cliffords, a specific circuit distribution.

Uses M05, M20, M23 · Gottesman §6.1.5

### M26 · How can exact code checks catch a wrong parity rule?

The [verification procedure](../verification/README.md) enumerates commuting independent frames through three wires. It compares the predicted kernel with direct conjugation using exact relative phases. Exhausting small frames tests the implementation while the proof covers arbitrary sizes.

Uses M04–M05, M22–M24 · Gottesman §6.1.2

### M27 · Do distinct cosets stay apart under approximation?

Represent each Clifford by its action on halves of Bell pairs. The resulting vectors have constant amplitude magnitude on affine binary supports. If the supports coincide, the third differences of the relative phase isolate a binary trilinear form. Its [rank bounds](../science/robustness.md) give a sharp separation from all Cliffords. See also the [stabilizer amplitude theorem](../references/README.md).

Uses M04, M17–M18 · Gottesman §§3.2, 6.1.2

### M28 · What is the cost of one missing early bit?

For each message, exactly repairable records occupy at most one coset. Every other branch incurs at least the trace-gap penalty. The [counting argument](../science/robustness.md) gives an average entanglement-infidelity floor for uniform records and a distinct worst-branch bound for a fixed protocol.

Uses M13, M15, M27 · Gottesman §3.4

### M29 · When might the parity arrive sooner?

An unresolved contribution shared by both decisions cancels in their parity. Independent delays need not cancel. The [proposed benchmark](../science/deadline.md) compares matched-error schedules and charges the early operation and remaining Clifford correction.

Uses M10–M12, M24, M28 · Gottesman §15.3.2

### M30 · What does the compiler guarantee on a new circuit?

Use the [model](../science/model.md) to identify the deadline, the [compiler](../science/compiler.md) to produce necessary and sufficient parities, and the [error bound](../science/robustness.md) to judge an undersized message. A claim about elapsed time additionally requires [timing evidence](../science/deadline.md) for that decoder and workload.

Uses M15, M22–M29 · Gottesman §§13.3.2, 15.3.2
