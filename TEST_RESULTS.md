# Test results

Candidates generated: 16 distinct mechanics, each scored on the
adapted O-2 rubric in CANDIDATES.md. All 16 scored >= 9/12.
Winner: Pocket Volcano, 11/12 (R2 O2 C2 B2 S2 E1). Top-3 diversity
check passed: terraforming farm vs past-run ghost relay vs
evidence-argument deduction.

## Entry text

Name: Pocket Volcano
Hook: You farm a tiny volcano that erupts every ninety seconds, racing to sow seeds in warm ash before the next blast redraws your island.
Core loop: In thirty seconds you dig three channels to steer lava, drop seeds behind a stone dam, then sprint harvesting glowing fruit as the crater rumbles.
Why replay: Wind, eruption shape, seed hand and the scarred island you inherit change every run; new seeds, tools and fruit contracts make each ninety-second harvest a fresh gamble you can retry instantly.

## Checks

- Lines: 4, labelled Name / Hook / Core loop / Why replay, in order.
- Characters: 524 including the trailing newline (gate: 1-800).
- Words: 88 (limit: 120).
- Bytes: 524, plain ASCII text.
- Run command (relative paths): `python3.13 -P -s main.py out1/entry.txt`
  and the same to `out2/entry.txt`.
- Determinism: both outputs byte-identical (cmp clean), sha256
  c671e3ef5cc493eb52686cf6649df0aa146b528b2da1c7d825a7c6b558b5f2ca
  for each. Test output directories removed after the check.
- Assert gate in main.py: 4 lines, label order, non-empty ASCII,
  1-800 characters, at most 120 words.
- Stdlib only (sys, pathlib); no banned calls; no secrets.
