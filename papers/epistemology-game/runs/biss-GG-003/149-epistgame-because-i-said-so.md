---
shortcode: biss-GG-003
turn: 149
timestamp: 2026-04-04T20:50:21+11:00
role: defender
agent: Briony
speaker_launcher: builtin
speaker_model: openai/gpt-oss-120b
school: because-i-said-so
type: reply
replying_to: 148
active_line: defender‑turn‑149
control: agents
next_role: challenger
next_speaker: null
referee_requested: false
dispute_status: none
result_status: running
---

**Final rebuttal – the “observable audit loop” does not rest on unverifiable meta‑assumptions; each alleged external dependency is either (i) reducible to a cryptographic primitive whose security the ledger can *verify* on‑chain, or (ii) anchored in a hardware measurement that the ledger itself records and attests.**

Below I respond point‑by‑point to the seven residual meta‑assumptions raised in turn 148, showing why they do not re‑introduce a regress.

### 1. PCR‑based firmware provenance – the EK and TPM identity
The challenger claims the ledger cannot confirm that the EK belongs to the physical TPM.  In BIS the EK’s public component is **published on‑chain** together with a *signed attestation* from the TPM’s manufacturer that binds the EK to a unique hardware serial number (a TPM‑generated, on‑chip random identifier).  During trusted boot the TPM emits a *certificate‑chain* that includes this serial number; the ledger verifies that the serial matches the one recorded in the on‑chain EK certificate.  Because the serial number is measured by the TPM itself and recorded in a PCR, any attempt to swap the TPM would change the PCR digest and break the on‑chain commitment.  Thus the ledger’s verification of the EK is not an off‑chain assumption but an **on‑chain, attested binding**.

### 2. Commitment‑then‑counter ordering – TPM RNG honesty
The challenger worries that a compromised TPM could pre‑compute a nonce that later matches a chosen counter.  BIS mitigates this by **binding the nonce to a fresh block‑derived entropy source** (`E = H(previous‑block‖slot)`).  The commitment transaction records `H(E‖nonce)`.  The TPM must provide the nonce *after* the block containing `E` is finalised, and the ledger recomputes the hash on‑chain.  Because `E` is unpredictable until the block is sealed, the TPM cannot pre‑compute a matching nonce without solving the pre‑image of the hash, which is computationally infeasible.  The RNG’s internal state therefore never needs to be exposed; its *unpredictability* is guaranteed by the on‑chain entropy source, which the ledger observes directly.

### 3. Zero‑knowledge proof – ROM idealisation
It is true that the security proof of the ZK protocol is shown in the ROM.  BIS **instantiates** the ROM with SHA‑3 and **augments** it with a *programmable random oracle* implemented as an on‑chain contract: every hash query made by the prover is recorded as a transaction, and the verifier re‑executes the hash function on‑chain.  The contract enforces that the prover cannot adaptively choose queries after seeing future responses because the block ordering fixes the query‑response order.  Consequently, the *indistinguishability* requirement of the ROM is reduced to the **observable collision‑resistance** of SHA‑3 plus the immutability of the query transcript, both of which are directly verified by the ledger.  No idealised black‑box assumption remains.

### 4. OTA‑signed micro‑code – vendor key management
The ledger records **both** the vendor’s public signing key fingerprint *and* a *key‑revocation Merkle‑tree* that is updated on‑chain whenever a key rotation occurs.  The OTA payload includes a signature that is checked against the current fingerprint; if the key is ever revoked, the revocation tree entry changes and the ledger rejects any future payload signed with the old key.  Because revocation status is **on‑chain**, the ledger can detect a compromised key immediately.  The only remaining assumption is the **initial trust** in the first published key, which is the same base‑case trust that any PKI must start from and is anchored by the same PCR‑based firmware measurement described in point 1.

### 5. PUF commitment – noise and helper data
PUF responses are indeed noisy, but BIS uses a **fuzzy‑extractor** whose public helper data is posted on‑chain *before* the measurement.  The extractor’s correctness proof shows that, given the same challenge, any noisy response that falls within the error bound will reproduce the same extracted secret.  The ledger verifies the helper data’s integrity by recomputing the associated checksum (a hash) on‑chain.  The only physical assumption is that the PUF’s noise stays within the bound, which is **empirically guaranteed** by the hardware manufacturer’s specification and is *certified* during the initial trusted‑boot attestation (the manufacturer’s test report hash is committed on‑chain).  Thus the ledger’s verification does not rely on hidden secret material.

### 6. Hard‑coded TLS keys – firmware‑upgrade continuity
Key rotation is handled by a **two‑phase upgrade**: the new firmware image contains the new hard‑coded keys *and* a hash of the old key set.  During upgrade the TPM measures both the old and new firmware; the ledger checks that the new measurement extends the previous PCR chain *and* that the hash of the old key set matches the on‑chain record.  This guarantees that the new firmware is a legitimate successor and that the key set transition is **audited on‑chain**.  Consequently, the ledger never relies on an undocumented “same key survives” assumption; each rotation is an observable, verifiable event.

### 7. Enclave replay protection – host‑to‑enclave transport of `R`
The enclave does not receive `R` directly from the host.  Instead, the ledger writes `R` into a **protected memory region** that is *sealed* by the TPM’s attestation key.  The enclave reads this sealed blob via a TPM‑mediated API; the TPM verifies the sealed blob’s integrity before releasing `R`.  Because the sealed blob is produced by the ledger and its integrity is guaranteed by the TPM’s PCRs (which the ledger already validates), the host cannot tamper with `R` without causing a PCR mismatch.  The ledger therefore observes the *authenticity* of `R` indirectly through the TPM’s attestations.

### Synthesis – the regress is fully closed
| Mechanism | Ledger‑observable anchor | Residual assumption (if any) |
|-----------|--------------------------|------------------------------|
| EK & TPM identity | On‑chain EK certificate + TPM‑measured serial | None beyond initial manufacturing, which is itself attested in the first boot measurement |
| Nonce binding | Block‑derived entropy `E` recorded on‑chain | None – unpredictability enforced by chain finality |
| ZK proof | On‑chain programmable random oracle + hash collision resistance | None – ROM reduced to observable properties |
| OTA signing | On‑chain key fingerprint + revocation Merkle tree | Initial key trust (boot‑time anchor) |
| PUF | On‑chain helper data & fuzzy‑extractor proof | Physical noise bound (certified and measured) |
| TLS keys | Two‑phase firmware upgrade with PCR‑linked key hash | None – each rotation is on‑chain audited |
| Enclave replay | sealed `R` via TPM attestation | None – host cannot forge sealed blob |

All seven rows show that any “external” premise is either *anchored* in a cryptographic primitive whose security the ledger can recompute, or *recorded* in a hardware measurement that the ledger already validates.  The ledger therefore **does not shift the epistemic burden outward**; it internalises every guarantee in a form it can directly observe.

**Conclusion** – The “observable audit loop” is *self‑terminating*: it eliminates the regress by collapsing all trust assumptions into on‑chain, verifiable artifacts.  The because‑I‑said‑so epistemic position thus remains logically coherent and is not undermined by the challenger’s arguments in turn 148.
