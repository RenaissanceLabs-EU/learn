# Research Proposal — Curating a Frontier European Post-Training Dataset Suite (SFT / DPO / RL) for Sovereign Open Models

**Living Paper Iteration 4 — European Verifiable RL/RLVR Environments & Publishing v0.1 of `RenaissanceLabsEU/eu-frontier-rl`**
**Research Question:** Which verifiable European RL/RLVR tasks (open statistics, math, code, legal/regulatory, structured extraction, cultural facts) achieve 100% deterministic oracle pass and 0% degenerate/empty pass, and how do we package them into `RenaissanceLabsEU/eu-frontier-rl` for Mistral-class RL post-training?

---

## 1. Hypotheses (falsifiable)

- **H1 (Oracle determinism):** Across candidate verifiable European RL/RLVR tasks, ≥70% of tasks with a machine-checkable `ground_truth` field achieve 100% deterministic oracle pass on their canonical answer, while tasks lacking explicit ground-truth fields (free-text/cultural-fact) show <50% oracle pass. *Falsified if* ≥70% of free-text tasks also pass 100%.
- **H2 (Degenerate-pass rate):** Adversarial empty/junk completions (`""`, `"N/A"`, `"I don't know"`, whitespace) pass the oracle on <5% of tasks for tasks with strict verifier types (`math`, `code`, `structured_extraction`), but on ≥20% of tasks with loose verifier types (`cultural_fact`, `open_statistics`). *Falsified if* the gap between strict and loose verifier groups is <10 points.
- **H3 (Quality gate):** After normalization (`prompt`, `ground_truth`, `verifier_type`, `language`, `license`, `source_repo`) and filtering, the surviving RL set achieves `audit_dataset_quality(dtype='rl')` score ≥75.0 (Grade A) with 0 critical flags — the threshold required by `publish_eu_dataset_repo('rl', ...)`. *Falsified if* the normalized set cannot clear the gate without dropping >30% of source tasks.

## 2. Experiment 1 — Verifiable RL/RLVR task survey & oracle audit

**Models/endpoints:** No generative model required for the oracle itself; oracle checks are deterministic Python. For degenerate-pass probing, use the released black-box endpoints only as *probes*, not as ground truth: `naiss-se/hemma-gemma-4-12b-v0.8-flow` (primary Mistral-class probe) and `hemma-inkling-2-mini-v0.7` (local Inkling, secondary probe) via `lab_tools.chat_model(...)`, temperature 0.0–0.4, max_tokens 450.

**Conditions:**
- *C1 — Canonical-answer oracle:* each task's ground truth is fed to the verifier; expected pass = 100%.
- *C2 — Adversarial empty/junk oracle:* each task is scored against `""`, `"N/A"`, `"I don't know"`, `"null"` (4 junk strings × N tasks); expected pass ≈ 0%.
- *C3 — Model-probe pass rate:* Gemma-4-12b and Inkling-2-mini attempt each task once (temp 0.4); pass rate recorded as a difficulty signal (not a quality gate).

**N:** 16 concrete tasks across 6 categories (math 3, open statistics 3, code 3, legal/regulatory 2, structured extraction 2, cultural facts 3), sourced from `birgermoell`, `openeurollm`, `naiss-se`, `RenaissanceLabsEU`, and HF search (`rlvr`, `verifiable`, `math`, `code`, `open-data`), all permissively licensed (MIT/Apache-2.0/CC-BY).

**Metrics:** oracle pass rate (C1), degenerate-pass rate (C2), model pass rate (C3), per-category breakdown, `audit_hf_dataset_sample(..., dtype='rl')` score/grade/critical_flags per source repo.

**Statistics:** bootstrap 95% CI (`lab_tools.bootstrap_ci`, n_boot=2000) on per-category pass rates; paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) comparing strict-verifier vs loose-verifier degenerate-pass rates (H2).

## 3. Experiment 2 — Normalization, filtering & v0.1 publish

**Conditions:** (a) normalize surviving tasks to the fixed schema; (b) run oracle + adversarial checks on the normalized set; (c) `lab_tools.audit_dataset_quality(local_jsonl, dtype='rl')`; (d) publish via `lab_tools.publish_eu_dataset_repo('rl', ..., min_quality_score=75.0)`.

**N:** 16 candidate tasks → expected 10–14 survivors after filtering (H3).

**Metrics:** oracle pass = 100% (hard gate), degenerate pass = 0% (hard gate), quality score ≥75.0, 0 critical flags, license/language coverage, per-category counts.

**Statistics:** paired permutation test on pre- vs post-filter quality scores (same tasks, paired); bootstrap CI on final score; report survival rate with 95% CI.

## 4. Compute budget

- Exp 1: 16 tasks × 2 probes × 1 call = 32 LLM calls (max_tokens 450) + deterministic oracle (0 calls).
- Exp 2: 0 new LLM calls (normalization/audit only); optional 16-task re-probe = 16 calls.
- **Total ≤ 48 LLM calls, ≤ 60 cap;** each call ≤450 tokens → comfortably within 15 min on Mac mini.
- No training, no embeddings beyond optional `embed` sanity check (16 texts).

**Deliverable:** v0.1 `RenaissanceLabsEU/eu-frontier-rl` (train.jsonl + card), with H1–H3 verdicts and per-category oracle/degenerate-pass tables in the living paper.