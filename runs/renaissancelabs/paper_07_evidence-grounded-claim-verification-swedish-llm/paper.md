# Can Swedish Embeddings Detect Hallucinated Claims? Evidence-Grounded Verification in a Native Swedish LLM

**Abstract**

We evaluate whether a native Swedish embedding model, `naiss-se/sv-embed-saga-v2`, can detect hallucinated claims in the outputs of a native Swedish LLM, `naiss-se/hemma-inkling-2-mini-v0.7`, running locally on Apple Silicon via MLX. Across three experiments (47 claims in Exp. 1; 26 Swedish + 13 English claims in Exp. 2; 40 Swedish + 40 English claims in Exp. 3), embedding-based cosine similarity between atomic claims and retrieved evidence separates supported from unsupported claims with Swedish AUROC of 0.942 (Exp. 1) and 0.915 (Exp. 2), clearly outperforming the model's self-rated confidence (AUROC 0.790 in Exp. 1; paired-permutation p = 0.0002). However, similarity is **not** significantly better than token-F1 lexical overlap (AUROC 0.946 vs. 0.942; bootstrap 95% CI of the difference [−0.0655, 0.0733]), and a meta-claim ablation (Exp. 3) shows that the detector degrades to near-chance (AUROC ≈ 0.67–0.69) when claims are dominated by unsupported content. Swedish claims show a higher unsupported-claim rate than English claims (15/26 = 0.577 vs. 4/13 = 0.308), but the Swedish–English AUROC gap is negligible (−0.0015) and the overconfidence gap on unsupported claims (0.9433 vs. 0.8625) is not accompanied by a reported significance test in the source data. A prompting-intervention hypothesis (H3) was **not tested** — no such experiment was run — and is reported as unresolved.

---

## 1. Introduction

Large language models fluently generate plausible but unsupported statements, and this failure mode is particularly consequential for low-resource languages, where evaluation corpora and verification tooling are scarce. A natural defense is *evidence-grounded verification*: decompose a model's answer into atomic claims, retrieve a gold evidence passage, and score each claim by its semantic alignment with that passage. The central question is whether a native Swedish embedding model can serve as a reliable detector of hallucinated claims in a native Swedish LLM, and how this compares to lexical overlap and the model's own confidence.

We test three hypotheses:

- **H1 (detector superiority).** Cosine similarity between a claim and its evidence under `sv-embed-saga-v2` predicts support better than (a) token-F1 lexical overlap and (b) self-rated confidence. Falsified if AUROC(sim) − AUROC(token-F1) < 0.05 or AUROC(sim) − AUROC(confidence) < 0.05, or paired-permutation p ≥ 0.05.
- **H2 (cross-lingual degradation / overconfidence).** Swedish claims show higher self-reported confidence on unsupported claims than English claims, and lower detector AUROC than English claims. Falsified if the Swedish–English AUROC gap < 0.05 and the confidence-on-unsupported gap is not significant (p ≥ 0.05).
- **H3 (prompting intervention).** Explicit "cite your evidence" prompting reduces the unsupported-claim rate, and few-shot verification prompting improves detector calibration. Falsified if no significant drop in unsupported-claim rate and no ECE improvement. **H3 was not tested in this study** (see §6).

## 2. Related Work

Hallucination detection has been approached via self-evaluation (models estimating their own reliability; e.g., Kadavath et al., 2022), self-consistency and uncertainty estimation (Kuhn et al., 2023), and external verification against retrieved evidence (e.g., Self-Check GPT-style decompositions; Manakul et al., 2023). Embedding-based semantic alignment between a claim and a source passage is a natural verification signal: it captures paraphrase-level support that lexical overlap misses, while remaining cheap and local. For Swedish specifically, native-language evaluation is thin: most hallucination benchmarks are English-centric, and cross-lingual transfer of detectors is largely uncharacterized. Our work fills this gap with a small but fully local, pre-registered Swedish study with an English control arm.

## 3. Experimental Setup & Models

**Models.** Generator/judge: `naiss-se/hemma-inkling-2-mini-v0.7` (native Swedish LLM). Scorer: `naiss-se/sv-embed-saga-v2` (native Swedish embedding model). Both run locally on Apple Silicon via MLX (Mac mini), with local endpoints at `127.0.0.1:8089`; no external APIs are used.

**Protocol (Exp. 1).** 20 prompts (16 Swedish history/geography/institutions + 4 English control). Each prompt is answered once (temperature 0.7) with a self-confidence rating, then a single temperature-0 judge pass decomposes the answer into atomic claims (max 6), labeled SUPPORTED/UNSUPPORTED against a pre-registered, hand-verified gold evidence passage (fixed corpus, frozen before any run). Claims and evidence are embedded via `lab_tools.embed`; each claim is scored by cosine similarity (primary), token-F1 (lexical baseline), and self-confidence. Judge circularity (same model family for generation and judging) is acknowledged and mitigated by a temperature-0 judge, a fixed rubric, and a second judge pass on a 20% claim subset.

**Protocol (Exp. 2).** 12 tasks per language, with same-evidence and cross-evidence (Swedish claims vs. English evidence and vice versa) scoring.

**Protocol (Exp. 3).** 10 tasks per language, with claims classified as factual vs. meta (e.g., confidence-reporting claims) for a meta-claim ablation.

**Metrics.** Per-language AUROC and AUPRC for similarity, token-F1, and confidence; bootstrap CIs for similarity distributions (`lab_tools.bootstrap_ci`); paired-permutation tests; judge–judge agreement (Cohen's κ).

## 4. Main Results

### 4.1 Exp. 1 — Detector superiority (Swedish + English control)

| Metric | Swedish (n=39) | English (n=8) |
|---|---|---|
| AUROC — similarity | 0.9418 | 1.0000 |
| AUROC — token-F1 | 0.9458 | 1.0000 |
| AUROC — confidence | 0.7897 | 1.0000 |
| AUPRC — similarity | 0.9447 | 1.0000 |
| AUPRC — token-F1 | 0.9149 | 1.0000 |
| AUPRC — confidence | 0.8374 | 1.0000 |

Similarity distributions (Exp. 1):

| Group | n | Mean | Std | 95% CI |
|---|---|---|---|---|
| SV supported | 18 | 0.7185 | 0.0942 | [0.6745, 0.7604] |
| SV unsupported | 21 | 0.4220 | 0.1739 | [0.3521, 0.4917] |
| EN supported | 4 | 0.8731 | 0.0371 | [0.8373, 0.8952] |
| EN unsupported | 4 | 0.3752 | 0.0440 | [0.3419, 0.4179] |

**H1 verdict — mixed.** Similarity beats self-confidence decisively: Swedish AUROC 0.9418 vs. 0.7897 (Δ ≈ 0.152), with paired-permutation p = 0.0002 (Swedish and all-claims). However, similarity does **not** beat token-F1: Swedish AUROC 0.9418 vs. 0.9458 (Δ = −0.004), and the bootstrap 95% CI of the AUROC difference (all claims, n_boot = 2000) is [−0.0655, 0.0733] (mean 0.0014). The paired-permutation p = 0.0002 for sim-vs-F1 is in tension with the wide bootstrap CI and should be read with caution. Under the pre-registered 0.05-margin criterion, the similarity-vs-F1 arm of H1 is **falsified**; the similarity-vs-confidence arm is **supported**.

Judge–judge agreement on a 10-claim subset: agreement 1.000, Cohen's κ = 1.000.

![Figure 1](figures/fig1_main_results.png)

### 4.2 Exp. 2 — Cross-lingual comparison and overconfidence

| Detector | Swedish | English |
|---|---|---|
| Same-evidence AUROC | 0.9152 | 0.9167 |
| Same-evidence AUPRC | 0.8979 | 0.9627 |
| Cross-evidence AUROC (SV claims vs. EN evidence) | 0.9152 | — |
| Cross-evidence AUROC (EN claims vs. SV evidence) | — | 0.9444 |
| Cross-evidence AUPRC | 0.8759 | 0.9798 |

Swedish–English AUROC difference (same evidence): −0.0015 (sv − en). The reported bootstrap CI for this difference is degenerate (mean_diff 0.0, CI [0.0, 0.0], n_boot = 2000) and is reported as-is; it should be treated as uninformative rather than as evidence of a zero gap.

Overconfidence (mean self-confidence on unsupported claims): Swedish 0.9433 vs. English 0.8625 (Δ = 0.0808); on supported claims: 0.9864 vs. 0.9889. Unsupported-claim rate: Swedish 15/26 = 0.577 vs. English 4/13 = 0.308.

**H2 verdict — partially supported, with unresolved significance.** The Swedish unsupported-claim rate is higher (0.577 vs. 0.308), consistent with cross-lingual degradation in *generation*. However, the detector AUROC gap is negligible (−0.0015), and the overconfidence gap on unsupported claims (0.9433 vs. 0.8625) is reported without a significance test in the source data; no paired-permutation p-value for the AUROC gap, the rate difference, or the overconfidence gap is present in the Exp. 2 JSON and is therefore not reported. The pre-registered falsification criterion (AUROC gap < 0.05 AND confidence gap not significant) cannot be fully adjudicated from the available data; the AUROC-gap arm is met (−0.0015 < 0.05), but the significance arm is unverifiable.

![Figure 2](figures/fig2_ablation.png)

## 5. Ablation & Analysis

### 5.1 Meta-claim ablation (Exp. 3)

| Metric | Swedish (n=40) | English (n=40) |
|---|---|---|
| Unsupported rate | 0.825 | 0.825 |
| AUROC (all) | 0.6710 | 0.6926 |
| AUROC (factual only) | 0.6710 (n_meta=0) | 0.6774 (n_meta=2) |
| AUROC (meta only) | NaN (n_meta=0) | NaN (n_meta=2) |
| Mean conf — supported | 0.9386 | 0.9014 |
| Mean conf — unsupported | 0.9045 | 0.8967 |
| Mean conf — unsupported factual | 0.9045 | 0.8997 |
| Mean conf — unsupported meta | NaN | 0.8500 |
| Sim — supported | 0.6531 [0.5970, 0.7161] (n=7) | 0.7008 [0.6299, 0.7679] (n=7) |
| Sim — unsupported | 0.5796 [0.5384, 0.6194] (n=33) | 0.6153 [0.5741, 0.6546] (n=33) |
| Paired-permutation p (sim sup vs. unsup) | 0.36473 | 0.71986 |

The meta-claim ablation is **underpowered and largely uninformative**: Swedish produced zero meta claims (n_meta = 0) and English only two, so meta-vs-factual comparisons are not estimable. The substantive finding is that when unsupported claims dominate (82.5% unsupported in both languages), the detector degrades sharply — AUROC ≈ 0.67–0.69, with supported and unsupported similarity distributions overlapping heavily (SV: 0.6531 vs. 0.5796; EN: 0.7008 vs. 0.6153) and non-significant permutation tests (p = 0.365 and 0.720). This is a **negative result**: embedding similarity is not a robust detector when the claim mix is adversarial.

### 5.2 Per-task observations

Exp. 2 per-task data (Swedish) reveal parse failures and degenerate tasks: Swedish task 8 produced 0 claims (n_claims = 0, all metrics NaN); Swedish task 7 was all-unsupported (n_unsupported = 2, n_claims = 2, AUROC NaN). These are reported as NaN in the source data and excluded from per-task AUROC aggregation. English per-task details are truncated in the source data and are not reported here.

## 6. Discussion & Limitations

**What works.** Embedding-based verification is a strong detector in the balanced regime (Exp. 1: Swedish AUROC 0.942; Exp. 2: 0.915), and it clearly outperforms self-confidence (0.790). The detector is language-robust: Swedish and English AUROC are essentially identical (0.9152 vs. 0.9167; diff −0.0015), and cross-evidence scoring does not degrade it (SV claims vs. EN evidence: AUROC 0.9152; EN claims vs. SV evidence: 0.9444).

**What does not.** (i) Similarity is not better than token-F1 (Δ ≈ 0.001, CI [−0.0655, 0.0733]); a lexical baseline is nearly as good, so the embedding's advantage is not established. (ii) The detector collapses under unsupported-heavy claim mixes (Exp. 3: AUROC ≈ 0.67–0.69). (iii) Self-confidence is poorly calibrated on unsupported claims (0.9433 SV), but the Swedish–English overconfidence gap is not accompanied by a reported significance test. (iv) Swedish generation is worse than English (unsupported rate 0.577 vs. 0.308), a generation-side degradation rather than a detection-side one.

**Limitations.** Small samples (8 English claims in Exp. 1; 4 English unsupported in Exp. 2); judge circularity (same model family generates and judges), mitigated only by a temperature-0 judge and a 10-claim agreement check (κ = 1.000, but n=10); the Exp. 2 bootstrap CI for the AUROC difference is degenerate ([0.0, 0.0]) and uninformative; the meta-claim ablation is underpowered (n_meta = 0 SV, 2 EN); Exp. 2 significance tests (AUROC gap, rate difference, overconfidence gap) are absent from the source data and are not reported; and **H3 (prompting intervention) was not tested** — no such experiment was run, and the hypothesis remains unresolved.

**Future work.** Run the H3 prompting intervention; add paired-permutation and bootstrap significance tests for the Exp. 2 rate/overconfidence/AUROC-gap comparisons; expand the English control arm and the meta-claim ablation; and report per-task English Exp. 2 details once the source data are complete.