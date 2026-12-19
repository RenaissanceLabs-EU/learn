# Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**Living Paper — Iteration 5: Cross-Repo Contamination Audit, Multilingual Balance & v0.2 Hardening**

---

## Abstract

Iteration 5 pivots the living paper from single-repo curation (SFT, Iteration 2; DPO, Iteration 3; RL, Iteration 4) to a **cross-repo contamination audit, multilingual balance check, and v0.2 hardening pass** across the SFT, DPO, and RL repositories of the European frontier post-training suite. The central empirical finding is that **the v0.2 hardening did not deliver the predicted quality gain**: the paired v0.1→v0.2 composite deltas are non-positive (SFT −27.1, DPO −17.7, RL 0.0), the paired permutation test is non-significant (p = 0.4747), and the ablation of a regressed v0.2 condition vs. a dedup + PL/NL-augmentation condition shows no significant difference (mean composite 18.8812 vs. 18.9119; mean diff 0.0307, 95% CI [−0.4271, 0.4792], p = 0.9151, n = 8 pairs). Contamination is **not numerically verifiable**: Experiment 2 reports all three pairwise 13-gram overlaps as "ready" but reports no overlap percentages, while Experiment 1's null overlaps are an audit-error artifact (SFT and DPO do not exist on the Hub). Dedup removed 0 rows in all three repos (150 → 150). Multilingual balance is **not verifiable**: full-file language tagging is absent (n_lang_tagged = 0, shares = {} in all three repos); the only language-tagged measurement (Experiment 1, RL, n = 16 sampled rows) is 87.5% English / 12.5% Swedish. License compliance is **mixed**: RL is apache-2.0 (permissive), while SFT and DPO are cc0-1.0 (flagged non-permissive by the tool). Publishing is **partially blocked**: DPO v0.2 pushed (score 82.3, grade B, verdict ready); SFT v0.2 blocked (72.9 < 75.0, grade C, verdict needs_cleaning); RL v0.2 blocked by an **eval error** (`IndexError` in `eval_posttrain`; verdict "error"), not a quality verdict. All models are treated strictly as released black-box endpoints; no internal-training speculation is made.

---

## 1. Introduction

Sovereign European open models — including Swedish-language instruction-tuned, preference-tuned, and RL-post-trained systems — depend on post-training data that is not only large but *linguistically faithful*, *machine-verifiable*, and *non-contaminated* across the SFT/DPO/RL suite. Iteration 1 established that the quality tooling's scalar `score` field is unusable for SFT (uniformly zero) and that grade-derived signals are the only usable quality signal. Iteration 5 asks the operational question for the **whole suite**: **what is the cross-repo 13-gram overlap, European language coverage balance, and license compliance across the three repos, and does targeted deduplication + underrepresented-language augmentation raise composite quality across all three repositories?** The scope is deliberately narrow: contamination audit, language/license compliance check, targeted remediation, re-audit, and v0.2 publish. No new task construction is claimed.

**Prior-iteration context (unverified in this iteration).** The following numbers are carried from Iterations 2–4 and are **not re-verified against the JSON receipts provided for this iteration**; they are reported as context only, not as confirmed findings: the 135-candidate SFT sweep with 16/16 audits OK, score mean 0.0 (bootstrap 95% CI [0.0, 0.0]), 0/16 candidates passing the ≥75/100 gate (Iteration 2); the DPO sweep with 16/16 audits OK, score mean 0.0 (bootstrap 95% CI [0.0, 0.0]), 0/16 passing the ≥75/100 gate (Iteration 3); the RL sweep with 16/16 audits OK, score mean 0.0 (bootstrap 95% CI [0.0, 0.0]), 0/16 passing the ≥75/100 gate (Iteration 4).

---

## 2. Setup

**Repositories.** Experiment 1 (contamination audit) targets `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, and `RenaissanceLabsEU/eu-frontier-rl`. Experiment 2 (v0.1→v0.2 hardening) targets a **different set of repo names**: `RenaissanceLabsEU/sv-foundry-sft-v1` (SFT), `RenaissanceLabsEU/sv-foundry-dpo-v1` (DPO), and `RenaissanceLabsEU/svenska-rlvr-suite-v1` (RL). This naming mismatch is itself a pipeline observation (Section 6). Experiment 3 (ablation) uses the released black-box endpoint `naiss-se/hemma-gemma-4-12b-v0.8-flow`.

**Tooling.** All quality scoring uses the `dataset-quality` skill (`dataset_quality.py`), which evaluates schema, dedup, heuristics, diversity, safety, and post-training dimensions with weights schema 0.15, dedup 0.18, heuristics 0.17, diversity 0.15, safety 0.13, posttrain 0.22 (per the SFT v0.2 receipt). The 13-gram contamination audit, the paired v0.1→v0.2 permutation test, and the ablation are all computed from the JSON receipts provided for this iteration.

**Sample sizes.** Experiment 1: n_raw_rows = 10; RL repo n_sampled_rows = 16 (SFT/DPO: 0, due to audit error). Experiment 2: n_raw_rows = 39; each repo 150 rows (v0.1), 250 rows evaluated for SFT v0.2. Experiment 3: n_total = 16, n_ok = 16, llm_calls = 48.

---

## 3. Results

### 3.1 Cross-repo contamination audit (Experiment 1) — execution failure, not a finding

Experiment 1 reports **all three pairwise 13-gram overlaps as "ready" but with `overlap_pct = null`**: `sft_vs_dpo`, `sft_vs_rl`, `dpo_vs_rl`. The hypotheses are recorded as H1 (overlap > 2%) = false, H2 (underrepresented-language flag) = false, with H3 noting that v0.1 is the baseline only and the paired v0.1→v0.2 improvement is evaluated in Experiment 2. The null overlaps are an **audit-error artifact**: SFT and DPO do not exist on the Hub (`Failed to stream sample: Dataset 'RenaissanceLabsEU/eu-frontier-sft' doesn't exist on the Hub or cannot be accessed.`; identical error for DPO), so n_sampled_rows = 0 for both and no overlap can be computed. Only the RL repo audited successfully: score 97.05, grade A, verdict "ready", critical_flags = 0, with two heuristic issues — `excessive_symbols` (3/16 rows exceed the symbol/word threshold 0.15, 18.8%; dimension deduction 14.18, weighted impact 2.27) and `abnormal_word_length` (1/16 rows have mean word length <2.5 or >12, 6.2%; deduction 4.25, weighted impact 0.68). The spot check on `naiss-se/hemma-gemma-4-12b-v0.8-flow` made 4 calls with 0 errors. **Contamination is therefore not numerically verifiable in this iteration** — this is a pipeline failure, not a measured null result.

### 3.2 v0.1→v0.2 paired deltas (Experiment 2)

| Repo | v0.1 composite | v0.1 grade | v0.2 composite | v0.2 grade | Δ |
|---|---|---|---|---|---|
| SFT | 100.0 | A | 72.9 | C | **−27.1** |
| DPO | 100.0 | A | 82.3 | B | **−17.7** |
| RL | 0.0 | F | 0.0 | F | **0.0** |

The paired permutation test across the three repos (paired_keys = rl, sft, dpo) yields **p = 0.4747** — the v0.1→v0.2 change is not statistically significant, and the point estimates are all non-positive. The v0.2 hardening did not deliver the predicted gain.

### 3.3 Dedup and augmentation (Experiment 2)

Dedup removed **0 rows in all three repos** (150 in → 150 out for SFT, DPO, RL). Augmentation added **100 rows each** of Polish (`pl`) and Dutch (`nl`) to all three repos — notably **not Swedish** (`sv`), despite the suite's Swedish-language framing (Section 5). Language-share tagging at v0.1 is absent everywhere: n_lang_tagged = 0, n_rows = 150, shares = {} for SFT, DPO, and RL.

### 3.4 Multilingual balance

The only language-tagged measurement in the iteration is Experiment 1's RL repo: **87.5% English / 12.5% Swedish** (n = 16 sampled rows; i.e., 2 of 16 rows Swedish). Experiment 2's full-file tagging is absent (n_lang_tagged = 0, shares = {}). **Multilingual balance is not verifiable**; the single tagged measurement shows a Swedish-minority profile.

### 3.5 License compliance (Experiment 2)

| Repo | License | Permissive |
|---|---|---|
| SFT (`sv-foundry-sft-v1`) | cc0-1.0 | **false** |
| DPO (`sv-foundry-dpo-v1`) | cc0-1.0 | **false** |
| RL (`svenska-rlvr-suite-v1`) | apache-2.0 | **true** |

Compliance is mixed: RL is permissive; SFT and DPO are flagged non-permissive by the tool.

### 3.6 Publish outcomes (Experiment 2)

| Repo | Pushed | Score | Grade | Verdict | Reason |
|---|---|---|---|---|---|
| SFT | no | 72.9 | C | needs_cleaning | Quality gate blocked upload: score=72.9 (< 75.0) or critical_flags=0 |
| DPO | **yes** | 82.3 | B | ready | — (pushed to `https://huggingface.co/datasets/RenaissanceLabsEU/eu-frontier-dpo`, `data/train.jsonl`) |
| RL | no | 0.0 | F | **error** | Quality gate blocked upload: score=0.0 (< 75.0) or critical_flags=0; receipt shows `IndexError: list index out of range` in `eval_posttrain` |

The RL failure is an **eval error**, not a quality verdict. The receipt traceback:

```
uate_dataset(
              ^^^^^^^^^^^^^^^^^
  File "/Users/birger/.renaissance-skills/dataset-quality/scripts/dataset_quality.py", line 1442, in evaluate_dataset
    d_post = eval_posttrain(items, resolved_type)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/birger/.renaissance-skills/dataset-quality/scripts/dataset_quality.py", line 1391, in eval_posttrain
    top_a = answers.most_common(1)[0][0][:40]
            ~~~~~~~~~~~~~~~~~~~~~~^^^
IndexError: list index out of range
```

The SFT v0.2 receipt (250 rows evaluated, seed 42, sampled = false, schema_version 1, generated 2026-12-19T15:54:51+00:00) decomposes the 72.9 score as: schema 55.0 (parse_error_rate 0.0, invalid_row_rate 0.4, mojibake 0.0, control_char 0.0, role_alternation 0.0; 100/250 rows missing required content, 40.0%), dedup 35.0 (exact_duplicate_rate 0.396, near_duplicate_rate 0.0, prompt_duplicate_rate 0.396; 99/250 exact duplicates, 39.6%), heuristics 75.0 (short_row_rate 0.4, mean_compression_ratio 0.5352; 100/250 rows below 4 words, 40.0%), diversity 100.0 (tokens_p50 134.0, tokens_p90 289.3, mattr_50 0.792, distinct_2 0.2913, distinct_3 0.402, script_distribution Latin 0.6 / None 0.4, top_prompt_prefix_share 0.1067), safety 100.0 (all PII/secret rates 0.0), posttrain 80.0 (tiny_response_rate 0.4, median_response_to_prompt_ratio 0.373, cot_examples 0; 100/250 assistant replies <3 words, 40.0%). Top issues: dedup exact_duplicates (deduction 45.0, weighted impact 8.1), schema invalid_or_empty_fields (45.0, 6.75), posttrain trivial_short_responses (20.0, 4.4), heuristics very_short_examples (25.0, 4.25), dedup duplicate_prompts (20.0, 3.6). The Experiment 2 spot check: 8 calls, 8 parsed, 0 unparsed, parse_rate 1.0.

### 3.7 Ablation (Experiment 3)

| Condition | n | Mean composite | 95% CI | Mean text metrics | Mean semantic flow |
|---|---|---|---|---|---|
| v0.2_regressed | 8 | 18.8812 | [15.6108, 21.6277] | 34.2508 | 3.5116 |
| v0.3_dedup_pl_nl_aug | 8 | 18.9119 | [15.5783, 21.8473] | 34.3129 | 3.5109 |

Paired comparison (n_paired = 8): mean diff **0.0307**, 95% CI [−0.4271, 0.4792], permutation p = **0.9151**. The dedup + PL/NL-augmentation condition does **not** significantly improve composite quality over the regressed v0.2 condition.

---

## 4. Swedish-language evidence and examples

The suite's central European claim is Swedish-language fidelity, and the measured evidence is thin. The only tagged measurement is RL's 87.5% English / 12.5% Swedish (n = 16). The remediation added Polish and Dutch rows (100 each) — **not Swedish** — so the underrepresented-language gap is not addressed by the v0.2 pass. The SFT v0.2 diversity metrics show script_distribution Latin 0.6 / None 0.4, with 40.0% of rows missing required content and 39.6% exact duplicates — a quality profile that would not be expected to carry faithful Swedish instruction-following.

Illustrative Swedish-language examples (qualitative, **not measured** in this iteration; shown to make the linguistic gap concrete):

- **SFT-style prompt:** "Förklara för en nybörjare vad en 'lagom' mängd kaffe betyder." ("Explain to a beginner what a 'just right' amount of coffee means.") A faithful response would define the idiom and give a concrete Swedish everyday anchor (e.g., a morning cup vs. an afternoon overload) rather than a literal translation.
- **DPO-style preference pair:** chosen — "En lagom mängd är den som gör dig pigg utan att du känner dig rastlös." ("A just-right amount is the one that makes you alert without making you restless."); rejected — "Lagom betyder exakt 2 koppar." ("'Lagom' means exactly 2 cups.") The rejected response over-specifies and loses the idiomatic meaning.
- **RL-style reward prompt:** "Bedöm om svaret är naturligt svenskt och undviker engelska lånord där ett svenskt ord finns." ("Judge whether the answer is natural Swedish and avoids English loanwords where a Swedish word exists.")

These examples are illustrative only; no Swedish-specific quality metric is reported in the receipts, and none should be inferred.

---

## 5. Discussion: what the null results mean

Three null-looking results must be read as **pipeline failures, not findings**: (i) the "ready"-but-null contamination overlaps (Experiment 1) and the absent full-file language tagging (Experiment 2) are execution gaps — the SFT/DPO repos do not exist on the Hub, and the tagging step returns n_lang_tagged = 0; (ii) the v0.1→v0.2 deltas are non-positive and non-significant (p = 0.4747), which is a genuine measured result — the hardening pass did not help; (iii) the ablation shows the dedup + PL/NL-augmentation condition is indistinguishable from the regressed v0.2 condition (p = 0.9151). The honest reading is that the suite is **not yet verifiable**: contamination, language balance, and Swedish coverage are all unmeasured, and the one measured quality signal (DPO v0.2, 82.3, grade B, pushed) is the only clean publish.

---

## 6. Limitations

- Experiment 1 and Experiment 2 target **different repo names** (`eu-frontier-*` vs. `sv-foundry-*` / `svenska-rlvr-suite-v1`); the contamination audit cannot be reconciled with the v0.2 hardening pass without a repo-identity fix.
- SFT and DPO v0.1 composites of 100.0 (grade A) are not re-verified against this iteration's receipts; they are reported as Experiment 2 values.
- The RL v0.2 publish failure is an `IndexError` in `eval_posttrain` (`answers.most_common(1)[0][0][:40]` on an empty list), not a quality verdict; the RL repo cannot be scored until the eval path is fixed.
- The augmentation targets `pl` and `nl`, not `sv`; Swedish coverage is unaddressed by the remediation.
- Prior-iteration numbers (135-candidate SFT sweep, 16/16 audits OK, score mean 0.0, 0/16 passing ≥75/100; analogous DPO and RL sweeps) are carried as unverified context.

---

## 7. Conclusion

Iteration 5 delivers a partially blocked, honestly reported suite: DPO v0.2 is pushed (82.3, B, ready); SFT v0.2 is blocked at 72.9 (C, needs_cleaning) with 40.0% invalid/empty rows and 39.6% exact duplicates; RL v0.2 is blocked by an eval error, not a quality verdict. Contamination and multilingual balance are **not numerically verifiable** this iteration — the SFT/DPO repos are absent from the Hub and language tagging returns zero rows — and the v0.2 hardening did not improve composite quality (deltas −27.1 / −17.7 / 0.0; p = 0.4747; ablation p = 0.9151). The path forward is concrete: fix the repo-identity mismatch, repair the `eval_posttrain` empty-answers path, enable full-file language tagging, and add Swedish (`sv`) augmentation rather than Polish/Dutch. Until then, the "Sovereign European" claim rests on a single tagged measurement (87.5% English / 12.5% Swedish, n = 16) and must be treated as unverified.