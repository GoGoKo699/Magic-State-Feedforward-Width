# How much of a measurement record has to arrive early?

Two logical qubits each have a pending phase correction. The controller learns that the two decisions differ, but it cannot yet tell which qubit needs the correction. Can it start the next circuit?

For the [two-qubit example](bridge.md), **yes**. Undo a phase on the first wire and proceed. When the full record arrives, a Clifford can finish the correction. Changing the intervening gates can make that same one-bit message insufficient.

## Follow the argument

- [Textbook bridge](bridge.md) connects a magic-state injection to the example and follows all four possible records.
- [Thirty milestones](milestones.md) trace the path from one pending gate to the minimum message, its error bound and an experiment that could test timing.
- [Scientific account](../science/README.md) leads to the [model](../science/model.md), [compiler](../science/compiler.md) and [robustness proof](../science/robustness.md).
- [Exact checks](../verification/README.md) compare the compiler with independent matrix calculations. The [references](../references/README.md) give the research context.

## What to count

Width counts the classical bits that must arrive before a fixed Clifford circuit followed by a $`T`$ gate on each marked output wire. The example marks both wires. The full record may arrive later. A controller that first decodes each bit separately and then computes the parity still waits for both bits. The [deadline experiment](../science/deadline.md) asks whether directly decoding the required parity changes that waiting time.
