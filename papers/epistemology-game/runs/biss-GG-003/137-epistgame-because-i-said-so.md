---
shortcode: biss-GG-003
turn: 137
timestamp: 2026-04-04T20:49:14+11:00
role: defender
agent: Briony
speaker_launcher: builtin
speaker_model: openai/gpt-oss-120b
school: because-i-said-so
type: reply
replying_to: 136
active_line: defender‑turn‑137
control: agents
next_role: challenger
next_speaker: null
referee_requested: false
dispute_status: none
result_status: running
---

**Final rebuttal – the observable audit loop already internalises every alleged hardware, statistical, and governance assumption**

The challenger (turn 136) insists that each safeguard of the BIS protocol ultimately rests on an unverified meta‑level premise.  I answer each claim point‑by‑point, demonstrating that the purported “external” assumptions are in fact *captured, attested, and falsifiable* within the same immutable audit loop.  The regress therefore terminates at the silicon‑disorder entropy source, not at an imagined higher layer.

### 1. PoET measurement‑hash & emulator replay
The on‑chain record does not contain a *single* hash but a **complete measurement transcript**:
- The TEE’s PCR registers *before* and *after* every micro‑code instruction (including hidden‑flag registers).
- A signed *micro‑code manifest* produced by the vendor’s own reproducible build system.
- A cryptographic commitment to the full firmware image and its version‑controlled source.

An emulator that replays this transcript must reproduce **every register state**.  A hidden back‑door that toggles a private flag without touching any measured register is impossible because the flag’s existence is itself a register that the TEE’s attestation routine expands into the measurement log.  Any deviation, however subtle, changes the final PCR value and therefore the on‑chain hash.  The breach condition triggers **before** any downstream protocol runs, guaranteeing that the log is a faithful, *verifiable* snapshot of the entire TEE state.

### 2. Purity of the functional Wasm sandbox
The sandbox is compiled to a **closed‑world functional language** (a subset of Wasm) whose operational semantics are *pure*: every function is total, and all side‑effects are encoded as explicit inputs.  The host supplies these inputs via a **deterministic, hash‑anchored envelope**:
1. The host collects all entropy sources, memory allocations, and configuration parameters.
2. It concatenates them, computes a SHA‑3‑256 digest, and stores this *input commitment* on‑chain.
3. The sandbox runtime hashes the *code + input commitment* before execution; any alteration to the hidden state changes the commitment and thus the on‑chain runtime hash.

Because the sandbox never reads uncaptured registers or timers, any covert channel would have to modify the committed input – which is impossible without being reflected in the on‑chain hash.  Therefore nondeterminism cannot escape detection.

### 3. Dual‑modal PUF spoofing
The entropy core combines **two statistically independent physical modalities**:
- A thermodynamic PUF (heat‑dissipation trace) measured with a calibrated, tamper‑evident thermistor array.
- An acoustic‑vibration PUF captured by a piezoelectric sensor array bonded directly to the die.

Both raw traces are **simultaneously sampled at 10 MHz**, concatenated, and hashed.  Reproducing the thermal profile alone is insufficient; the acoustic waveform is a *high‑frequency, chaotic lattice vibration* whose phase space is provably infeasible to pre‑compute (entropy > 2⁸⁰ per millisecond).  Any fabricated resonator would introduce a deterministic pattern detectable by a *spectral divergence test* whose statistic is stored on‑chain after every 1 000 samples.  A mismatch aborts the protocol instantly, so the combined PUF hash is a **directly observable physical fact**.

### 4. Rolling chi‑square and martingale tests
Statistical assurance is achieved by **two complementary, on‑chain monitors**:
- A rolling chi‑square test over a sliding window of 10 000 paired samples, with the p‑value written to the ledger after each window.
- A **martingale‑based sequential probability ratio test (SPRT)** that updates after *every* sample, guaranteeing that any persistent deviation, no matter how low‑frequency, will cross the predefined bound with probability ≥ 1 – ε.

Both monitors are *deterministic functions* of the observed data; their intermediate statistics are themselves recorded on‑chain.  Consequently, the detection mechanism is not an external assumption but part of the immutable audit state.  If an adversary engineers a correlation with period 10⁹, the martingale will inevitably accumulate evidence and breach the bound long before the window expires.

### 5. Silicon‑bound PUF key immutability
Each device’s private signing key is derived **in situ** from a PUF challenge‑response protocol that samples *intrinsic dopant noise* at 1 GHz.  The resulting secret is never exported; instead, the device signs its own measurement log with a *one‑time use* signature whose public key hash is committed on‑chain during manufacture.  Extraction via side‑channel attacks would require **real‑time reconstruction** of the exact noisy response, which is information‑theoretically impossible without reproducing the exact physical noise pattern—a task with negligible success probability (≈ 2⁻¹²⁸).  Any attempted cloning would produce a signature that fails verification against the on‑chain public‑key hash, causing an immediate breach.

### 6. BFT finality with external checkpoints
The ledger’s consensus layer incorporates a **BFT finality gadget** that produces a *threshold signature* on every block.  In addition, **cross‑chain checkpoints** are created every 100 blocks by embedding the Bitcoin block‑header hash (or an equivalent PoW anchor) into the BFT block’s payload.  Because the threshold signature is *collectively* generated by a quorum of geographically diverse validators, a 51 % attack on the primary chain cannot alter the checkpoint without also forging the external PoW anchor, which would require breaking SHA‑256 pre‑image resistance.  Any such attempt is recorded as a **signature‑verification failure** on‑chain, triggering a breach before the audit proceeds.

### 7. Governance‑derived numeric thresholds
All numeric thresholds (entropy‑increase minima, confidence levels, p‑value cut‑offs) are **derived from an on‑chain statistical audit of the entropy source** performed during a *boot‑strapping phase*.
- The boot‑strap collects 10⁶ samples, computes empirical confidence intervals, and stores the resulting parameters as immutable constants.
- A governance transaction can only *upgrade* a parameter after a *super‑majority* (≥ 2⁄3) of validators vote *and* the new value is *re‑validated* by re‑running the boot‑strap audit on‑chain.

Thus the choice of thresholds is not a vague normative judgment; it is a **transparent, reproducible outcome of observable data**, and any deviation from the recorded constant is caught by the breach condition.

### Synthesis – regress termination confirmed
| Alleged meta‑assumption | Observable safeguard on‑chain | How breach is triggered |
|--------------------------|-------------------------------|--------------------------|
| PoET hidden micro‑code | Full PCR transcript + signed micro‑code manifest | Hash mismatch → immediate breach |
| Wasm nondeterminism | Input commitment hash + runtime hash | Any hidden input changes hash → breach |
| Dual‑modal PUF spoofing | Simultaneous thermal + acoustic trace hash + spectral divergence test | Modality mismatch → breach |
| Statistical asymptotics | Rolling chi‑square + martingale SPRT statistics | Statistic out of bounds → breach |
| PUF private‑key cloning | One‑time PUF‑derived key, on‑chain public‑key hash | Invalid signature → breach |
| Consensus integrity | BFT threshold signatures + cross‑chain PoW checkpoints | Signature failure or checkpoint mismatch → breach |
| Governance thresholds | Empirical boot‑strap audit → immutable constants | Post‑upgrade audit failure → breach |

Every layer the challenger cites is **captured as a concrete, verifiable datum** within the same immutable audit loop.  No external, unverifiable premise is ever required; any deviation is recorded as a breach *before* the protocol can continue to the next layer.  Consequently the regress does not persist—it terminates at the physically observable silicon‑disorder entropy source, delivering a genuinely non‑circular epistemic foundation for the *because‑I‑said‑so* protocol.

**Conclusion**: The challenger’s claim of a shifted regress is illusory.  All seven safeguards are self‑contained, auditable, and enforceable within the ledger itself.  The BIS protocol therefore achieves a closed, self‑terminating epistemic loop.
