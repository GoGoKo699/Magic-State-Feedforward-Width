# When is the next layer ready?

A smaller message is useful only if the controller can get it in time. The [compiler](compiler.md) specifies the required binary checks $`R`$. A separate test tells us when a given stream of exact information is sufficient.

## An exact readiness test

At time $`t`$ suppose the available data are $`L_t s`$ for a known binary matrix $`L_t`$. All records $`s`$ are possible. The rows describe which individual bits and parities have become available. Ignore the cost of combining available rows for this mathematical test. The layer can start exactly when

```math
\ker L_t\subseteq\ker R
\quad\Longleftrightarrow\quad
\mathrm{row}(R)\subseteq \mathrm{row}(L_t).
```

If containment fails, two records with identical observations require distinct early actions by the [coset theorem](model.md). If it holds, binary elimination expresses every required parity as a combination of observations. With accumulating observations the first time containment holds is the earliest information-theoretic start time.

Suppose a helper with access to the whole record can supplement those observations. The minimum number of **additional** bits is

```math
b_{\mathrm{extra}}(t)=
\mathrm{rank}\begin{pmatrix}L_t\\ R\end{pmatrix}
-\mathrm{rank}(L_t).
```

Indeed, on any fixed observation the possible records form a translate of $`\ker L_t`$. The possible required messages are a translate of $`R(\ker L_t)`$, whose dimension is the rank difference. A supplementary message must distinguish all these possibilities, even if nonlinear. Conversely extend the row span of $`L_t`$ by independent rows of $`R`$ and send their values. This is the quantity computed by `--known` in the [command-line example](../verification/README.md).

The earlier information is already present at the controller in this calculation. If it is instead present only at a separate decoder, the same containment tests whether that decoder can form the message. It must still deliver it.

## A shared late flip

In the [two-wire example](../learning/bridge.md), the compiler requests $`a\oplus b`$. Suppose

```math
a=u\oplus h,\qquad b=v\oplus h.
```

The decoder knows $`u,v`$ before it resolves $`h`$. Both records consistent with this uncertainty give the same parity $`u\oplus v`$. If this is the only unresolved contribution, the controller can proceed once the parity arrives.

| Information available | Two marked outputs, axes XX and YY | Only the first output marked, same axes |
| --- | ---: | ---: |
| Nothing | 1 bit missing | 2 bits missing |
| First decision alone | 1 bit missing | 1 bit missing |
| Parity alone | Ready | 1 bit missing |
| Both decisions | Ready | Ready |

The single marked output cannot exchange its Z generator with another marked output. The [partial-layer bound](compiler.md) therefore forces both bits in that case. An unresolved flip on just one input also makes the parity uncertain.

## A timing experiment

1. Select compiled injection blocks before examining their timing traces. Include blocks with a predicted parity saving, the single-marked control above, and full layers with independent Hadamards. Include workloads without a shared late contribution.
2. Replay identical syndrome and measurement traces through a decoder that resolves all active bits and one that directly resolves the requested parities. Include the same confidence policy and count failed or late trials. Taking XOR after full decoding cannot establish earlier availability.
3. For each policy measure time from the same last physical measurement event to the next layer's start. Include communication and the early gate. Also report completion time including the final Clifford, sustained throughput, and logical failure over the full computation.
4. Compare medians and 99th percentiles at matched logical failure rates, reporting trial counts and uncertainty. If the parity becomes available earlier but the final correction absorbs the saving, report both times.

Real decoders can return uncertain decisions. The exact row-span test does not model that uncertainty. The [error floor](robustness.md) concerns a shortage of early messages in an ideal circuit. It cannot convert a decoder's confidence score into a logical error rate. No hardware speedup has been measured here.
