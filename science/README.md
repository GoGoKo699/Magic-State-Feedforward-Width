# From a deadline to a circuit

An injection can leave a phase correction on a logical wire. Some pending corrections remain Clifford operations when carried through the next layer. Others do so only in combination. The useful question for a decoder is which records can trigger **the same early action**.

| Question | Result and proof |
| --- | --- |
| Which records can share an action? | [Model and coset theorem](model.md). The allowed differences form a binary subspace. Its codimension is exactly the required message length, even with nonlinear encoding. |
| Which bits should the decoder request? | [Compiler](compiler.md). Propagate Z generators, group marked sites, and solve binary equations. Each transmitted bit is a single decision or the parity of two decisions. The same construction emits the late Clifford with its signs. |
| Can a shorter message approximate the computation? | [Error floor](robustness.md). A Clifford carried through a T layer either stays Clifford or has bounded overlap with every Clifford. A counting argument gives the penalty for a short message. |
| When are the necessary bits available? | [Readiness](deadline.md). Test containment of two row spaces and compute how many additional facts are missing. Actual decoder latency requires a timing experiment. |

## Two ways to read the proofs

For an implementation start with the [four possible records](../learning/bridge.md), then compare the [code](../feedforward.py) with the compiler's grouping rule. The [tests](../verification/README.md) use an independent matrix criterion to check that no additional record differences can be deferred.

For the approximation bound read the model and the compiler's Clifford criterion first. The proof then reduces a normalized trace to a phase average on an affine binary space. The key obstruction is that a certain symmetric trilinear form can have rank zero or rank at least two in its first argument, but never rank one. The [references](../references/README.md) identify the stabilizer and finite-difference ingredients.

The exact-width theorem fixes the intervening gates, the correction alphabet and the timing of the two messages. Resynthesizing the circuit, using correction qubits or measuring again can change the optimum.
