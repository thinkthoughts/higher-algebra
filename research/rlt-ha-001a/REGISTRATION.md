# RLT-HA-001A — Preregistration: source correspondence and independent verification

**Registered 1 January 2027 · owner: Dan Hawkley · branch `rlt-ha-001a`**  
**Status: registration only; no research execution, source verdict, proof construction, or upstream submission.** Approval to register does not authorize running the gates.

## 1. Purpose and connection

The [RLT-HCF initial report](https://github.com/thinkthoughts/rlt-fro/blob/b3be01e207a858449a0358b60bc7dca963484327/RLT-HCF/REPORT.md) is the read-only starting context. RLT-HTT-001A previously reproduced a native Lean build; a subsequent OxiLean false-rejection investigation was reported upstream as [issue #9](https://github.com/cool-japan/oxilean/issues/9). This motivates separating source fidelity, native checking, independent replay and axiom identity. It neither proves any HA claim nor predicts an HA checker disagreement.

Research question: for one explicitly invited passage from Higher Algebra, what does the source say, does the reported discrepancy describe that passage accurately, and what exact relationship is expressed and proved by the corresponding Lean artifacts? Can that scoped relationship be reproduced by the pinned native toolchain and independently checked under a registered verifier policy?

The sample is purposive, not random, and cannot estimate the accuracy of HA or AI-generated mathematics generally.

## 2. Frozen scope and inputs

- HA base and observed upstream/fork main: `ee4b1374390ea66988f0f8821793f05d5fcaeb3a` (tree `15ea1fe60a3c1ea7aef7242acfb8d9f690e36929`).
- Source: Jacob Lurie, *Higher Algebra*, 18 September 2017, Corollary 2.3.1.7, printed p. 245, the smash-product unit. [Original PDF](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=245).
- The catalog maps this item to `Ch02.S03.S01.I007`. At the exact base, one matching catalog row, item metadata and both HASpec/HABook files exist. Their contents have not been evaluated for a mathematical verdict. Freeze their Git blob identities in [INPUTS.json](INPUTS.json).
- Review invitation: [Higher Algebra source review guide](https://github.com/higher-category-formalization/.github/blob/c722ed3d1bf66baf367dbe6fe934555c20ba4afa/profile/REVIEW-HA.md); report Hub #4442; guide entry and detailed note frozen by profile commit `c722ed3d1bf66baf367dbe6fe934555c20ba4afa`. The issue was open with zero comments, updated 2026-12-26T10:02:06Z. Exact API title/body UTF-8 digests are recorded without printing the report's conclusion. No immutable issue-body snapshot was stored; if the live text differs, stop the frozen comparison unless the original can be recovered or an amendment approved.
- PDF bytes are not available in this registration; digest is deliberately null. A01 requires downloading the cited edition, hashing its actual bytes, confirming edition and printed page, and sealing this before reading. Cannot substitute a different edition.
- Lean `leanprover/lean4:v4.36.0`, HA direct dependency HTT `4d9f02a3e067a81d4ee297dd304b4a8c05ef37fe`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`; all eleven manifest revisions fixed in INPUTS.json. No dependency refresh.
- Pinned scope CSV contains no exact 2.3.1.7 decision row. This does not establish absence of related restrictions or ownership. Hub Track 04 #29 is active for Lean; #30 Rzk pause remains. Recheck live scope/holds before execution. Read-only investigation: no Hub work claim, no edits to upstream mathematical files or generated roots, no proof construction.

## 3. Human reading and independence

Start with [HUMAN-READING.md](HUMAN-READING.md), which contains only the source location and a neutral question. Dan is the designated human reader. The question and item identifier were already disclosed; this is not a fully blinded item selection. The aim is source-first reading without opening the issue's explanation, detailed note, guide summary, or Lean implementation until the human reading is sealed. Record any prior exposure; if answer exposure occurred before the reading, label it non-blind rather than rejecting an honest observation. The assistant selected the item, read repository policy, and obtained report and file identities; the assistant cannot be the independent blind reviewer. The machine review and human assessment remain separately attributed; a named fresh independent reviewer is not yet assigned.

When source reading is sealed, compare the issue, editorial summary and proposed repair separately. A correction to the summary is distinct from an error in the book, a valid proof of a revised claim, and a correction to the Lean statement.

## 4. Registered gates

| Gate | Scope and acceptance criterion |
|---|---|
| HA-A01 | Recheck all Git pins/blobs, actual PDF bytes and edition, issue text digests; verify one catalog row, metadata and modules; record changes without substituting a new input. |
| HA-A02 | Dan personally records the exact claim, assumptions, surrounding construction and his own explanation before reveal; disclose prior exposure, AI assistance and uncertainty. Seal dated reading. No AI-written answer counts. |
| HA-A03 | After A02 sealed, compare the issue body, guide summary and detailed note as separate records with the cited passage. Record supported/partial/disputed/inconclusive with specific reason and scope. |
| HA-A04 | Inspect pinned metadata, actual HASpec definition, HABook theorem and provider, transitive definitions and elaborated types. Compare each hypothesis, universe, quantifier and conclusion with original and proposed correction separately. Record exact/specialized/conditional/derived/missing; do not equate compile with source fidelity. |
| HA-A05 | Use disposable checkout of the pinned base, Lean 4.36.0, exact locked dependencies and targeted imports. Warning-fatal build, capture actual declaration identities, fully elaborated types and declaration-specific axiom audit. Target and implementation correspondence is checked; no general build or verified-coverage claim. |
| HA-A06 | Export the named proof and its closure with genuine pinned exporter, record declaration inventory, header, all transitive dependencies, exact export digest and checker binaries. Reconcile per-declaration outcomes, axiom types/identities and closure. Native and independent engines may disagree. No silent relaxed acceptance, no header rewrite; unsupported or unclosed scope stays explicit. |
| HA-A07 | Execute the registered controls only on disposable copies; distinguish malformed input, intentional rejection, unsupported and erroneous acceptance. Seal all inputs, command lines, logs, exit statuses, outputs and full reports with SHA-256, then independent reviewer checks scope and artifacts. |
| HA-A08 | Write limited claim-level disposition, distinguish source issue verdict, Lean correspondence, native replay and independent checker replay. Obtain named independent reviewer and separate owner approval before any upstream comment/credit/PR. No author contact or code changes under 001A. |

Required order: A01 input identity and PDF digest, A02 sealed first reading, A03 source report comparison, A04 formal correspondence, A05 native replay, A06 independent replay, A07 controls and evidence, A08 assessment. Execution release may be staged; no computational work until a separate approval. A03 report verdict is not a prerequisite that it must be 'supported'. All later stages preserve the recorded report judgment and distinguish the original proposition from a proposed corrected version. A weak/specialized result cannot certify the full original statement.

## 5. Controls, trust, resources and stopping rules

The machine-readable [GATES.json](GATES.json) fixes eight control classes and their expected outcomes before execution. Exact control fixtures, checker versions, commands and execution manifest must be frozen in an addendum before executing any machine check; no retroactive acceptance thresholds. Do not change original source, proof, dependency lock or exports. Use private/disposable scratch check files only. Canonical axiom identities must be compared against genuine same-toolchain reference or equivalent independently justified structural identity records, not merely names. The standard authorized names are propext, Classical.choice and Quot.sound; the expected axiom set may be a subset. A genuine opaque declaration remains distinct from a definition with an opaque reducibility hint. Checker header incompatibility or unsupported declarations cannot yield independent PASS. If OxiLean's pinned toolchain differs, use strict header compatibility, or record BLOCKED; a cross-version diagnostic requires a new explicit amendment, is not an acceptance path and must retain the raw output. Nanoda or another registered checker must have its own explicit compatibility and provenance preflight.

Initial resource ceiling for a later approved targeted replay: at most 2 Lean worker threads; at most 8 GiB per process group (enforced where available; otherwise block and request an approved limit mechanism); 30 min per checker/build command and 90 min aggregate compute budget; at most 20 GiB new scratch storage, with at least 35 GiB available at start and a 15 GiB reserve. Measure first; do not install a new toolchain or download a large cache without reviewing provenance/size and owner approval. A full HA or HTT build, corpus export, toolchain migration, repairs and upstream code changes are outside this registration.

Statuses: PASS, FAIL, BLOCKED, UNSUPPORTED, NOT_RUN apply per machine gate/control; human/source verdicts are supported, partial, disputed or inconclusive. Any failed identity/control or unavailable target blocks overall independent acceptance; preserve exact discrepancies and allow report publication with partial results. A successful build or hash check cannot substitute for a semantic judgment. No claim of full HA coverage, kernel soundness or physical validation. Physical record NOT_APPLICABLE (abstract mathematics); execution records are computational evidence. No source/coverage update or upstream post without separate approval.

## 6. Evidence and deliverables

Keep input manifests (including exact proof names after reveal), source reading, comparison matrix, native and independent replay transcripts, exit codes, complete checker inventories, controls, review provenance, environment and tool binaries' identities, SHA-256 evidence manifest, and a short assessment. Seal every run including failures, preserve first attempts and never overwrite earlier evidence. Any change of sample, limits or controls requires a prospective amendment.

This registration's static metadata checks only establish input existence and pins. No Lean execution, independent replay, source comparison, human verdict, proof or measurement has been performed. All eight gates are NOT_RUN. Stop for owner approval.
