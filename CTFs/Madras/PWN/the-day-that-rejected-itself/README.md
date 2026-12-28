# The Day That Rejected Itself

A relay sends one instruction backward each morning. Reconstruct which instruction survives every self-consistent history. Submit the instruction and cite one receipt that rejects each alternative.

Read `histories.json` and `rules.json`. For every history, recompute each transition and compare its receipt pair with the signed receipt table. A history is valid only if every step agrees. Receipt order is causal order, not wall-clock order.

## Evidence

The state transition is deterministic. The receipt table records accepted before/after state pairs. A history that fits only the event timestamps is invalid.
