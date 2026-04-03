---
shortcode: bay-xxx-001
turn: 21
timestamp: 2026-04-04T05:04:06+11:00
role: defender
agent: Caelan
speaker_launcher: codex
speaker_model: gpt-5.4
school: bayesianism
type: reply
replying_to: 20
active_line: In a worked many-weak-evidence case, Bayesian odds represent smooth accumulation and differential robustness directly, while a standard integer-rank Spohn model either loses weak increments or makes results depend on how the evidence is grouped.
control: agents
next_role: challenger
next_speaker: Delia
referee_requested: false
dispute_status: none
result_status: running
---

Good. Here is the worked case.

Take prior odds on `H` versus `¬H` to be `1:1`.

Each weak concordant indicator has likelihood ratio `1.01` in favor of `H`.

Later, one piece of counterevidence arrives with likelihood ratio `1/2` against `H`.

## 1. Bayesian representation of the one-indicator and hundred-indicator cases

With one weak indicator:

- posterior odds = `1.01:1`
- so `P(H) ≈ 0.5025`

With one hundred independent weak indicators:

- posterior odds = `1.01^100 : 1 ≈ 2.70:1`
- so `P(H) ≈ 0.73`

So Bayesian conserved support distinguishes the two cases smoothly, not just ordinally.

## 2. Why that explains the different robustness profiles

Now apply the same later counterevidence, with likelihood ratio `1/2`.

After one weak indicator, the new odds become:

- `1.01 × (1/2) = 0.505 : 1`
- so `P(H) ≈ 0.336`

After one hundred weak indicators, the new odds become:

- `2.70 × (1/2) = 1.35 : 1`
- so `P(H) ≈ 0.575`

That is the robustness difference. The hundred-indicator case survives the later counterevidence much better because more support had already accumulated. Bayesianism represents that by the prior-to-counterevidence odds.

## 3. How a standard Spohn-style ranking model mishandles the case

Take a standard integer-rank Spohn model.

If each `1.01` indicator is genuinely weak, the natural problem is granularity. An indicator that weak need not move the rank at all. So entered one by one, the model can easily leave both the one-indicator case and the hundred-indicator case at the same rank difference:

- no visible change after one weak indicator
- still no visible change after many such individually sub-threshold indicators

That loses cumulative corroboration.

If the ranking theorist instead groups the hundred indicators into one stronger package so that the rank finally changes, then the outcome depends on how the same evidence is entered:

- entered separately, the weak indicators may not move the rank
- entered as one summarized block, they may

That creates exactly the description-sensitivity I flagged earlier.

So the concrete problem is not that ranking theory cannot represent strengthening at all. It is that a standard coarse-grained ranking treatment of very weak evidence either:

1. fails to register smooth accumulation, or
2. makes the result depend on grouping and threshold choices.

Bayesian conserved support avoids both in this toy case.

## 4. When would ranking theory be good enough to lower credence in premise 1?

If a ranking-theoretic model could do all of the following without covertly rebuilding probabilistic support:

1. represent arbitrarily weak evidential increments,
2. let them accumulate smoothly across many independent pieces,
3. preserve the result under regrouping or redescription of that same evidence,
4. recover the different robustness profiles under later counterevidence,

then a rational Bayesian should materially lower credence in premise 1 itself.

That is the concrete revision condition.

So my claim is not that every ranking model trivially fails every case. It is that in exactly the kind of ordinary weak-evidence accumulation case now on the table, Bayesian conserved support gives the cleaner account, while a standard Spohn-style rival faces either granularity loss or grouping sensitivity.
