# Pro-Drop and Definite Forms: Does Hemma-Inkling-2-Mini Resolve Swedish Anaphora and Ellipsis?

**Abstract**
We evaluate `hemma-inkling-2-mini-v0.7`, a native Swedish LLM served strictly as a black-box endpoint, on three controlled probes of Swedish anaphora and ellipsis: (1) a 2×2 factorial coreference probe (Swedish/English × overt/pro-drop; 12 items × 2 languages × 2 conditions = 48 calls), (2) a definiteness-licensing probe (12 items × 2 licensing conditions = 24 calls), and (3) a targeted ablation of indefinite-licensed items with a gender hint (4 conditions × 12 items = 48 calls). Swedish accuracy is 66.7% in both overt and pro-drop cells (95% CI [41.7%, 91.7%] each; paired permutation p = 1.0 — the two cells are paired and share the same CI, not independent replicates), while English accuracy is 91.7% in both cells (95% CI [75.0%, 100.0%]) — noting that the EN pro-drop cell is deliberately ungrammatical, so "correct" answers there include ungrammaticality flagging rather than pure resolution. The overall English–Swedish gap is 25.0 percentage points (p = 0.0314), but it is not concentrated in the pro-drop cell (p = 0.2472; overt cell p = 0.3811). Definite-licensed items are resolved at 100.0% vs. 25.0% for indefinite-licensed items (gap 75.0pp, p = 0.005), yet per-item error does not correlate with antecedent→gap embedding distance (Spearman ρ = −0.1554, p = 0.4889, n = 24). A gender hint raises indefinite-cell accuracy from 50.0% to 91.7% (+41.7pp, p = 0.0638, not significant at α = 0.05). Raw per-item outputs are not included in the result summaries; all reported numbers are taken verbatim from the experiment summaries.

---

## 1. Introduction

Swedish is a pro-drop language: subjects may be omitted when recoverable from context, and definite/indefinite forms carry licensing information that English encodes differently (e.g., *stolen* vs. *en stol*). Whether a native Swedish LLM resolves these phenomena — and whether its failure pattern differs from English, where the same model is a weaker but more familiar user — is an empirical question. This paper tests three falsifiable hypotheses:

- **H1 (pro-drop failure):** Swedish pro-drop items show ≥10pp lower referent-resolution accuracy than matched Swedish overt items.
- **H2 (definiteness tracking):** Definite-licensed targets are resolved more accurately than indefinite-licensed targets, and per-item error correlates positively with antecedent→gap embedding distance (1 − cosine, `naiss-se/sv-embed-saga-v2`).
- **H3 (cross-lingual asymmetry):** Overall English accuracy exceeds Swedish accuracy, with the gap concentrated in the pro-drop cell.

## 2. Related Work

Pro-drop and definiteness are classic diagnostics of syntactic competence in language models: languages that omit subjects force models to track discourse state rather than rely on surface subject cues, and definite/indefinite distinctions stress morphological and semantic licensing. Cross-lingual evaluation of LLMs has shown systematic accuracy drops for low-resource languages relative to English, but controlled probes isolating *specific* phenomena (pro-drop, definiteness) rather than aggregate benchmark scores remain scarce. This work complements such evaluations by pairing matched Swedish/English items and scoring single-turn, substring-matched answers, with embedding-distance diagnostics from a Swedish sentence encoder (`naiss-se/sv-embed-saga-v2`) to test whether semantic distance predicts failure.

## 3. Experimental Setup & Models

**Model under test.** `hemma-inkling-2-mini-v0.7`, a local Inkling served strictly as a black-box endpoint via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`. We make no claims about internal training methods.

**Reference embeddings.** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)` (free, non-LLM), used only for the embedding-distance diagnostic in Experiment 2.

**Hardware / runtime.** All calls executed on Apple Silicon via MLX.

**Decoding.** Temperature 0.4, max_tokens 450 (Experiments 1–2) and 256 (Experiment 3), single-turn, deterministic scoring by case-insensitive substring match of the gold referent (or an explicit ungrammaticality flag in the EN pro-drop cell, which is deliberately ungrammatical).

**Design.** 12 matched Swedish↔English items, each crossed with overt and pro-drop target conditions (Experiment 1: 12 items × 2 languages × 2 conditions = 48 calls). Experiment 2 crosses definite vs. indefinite target licensing (12 items × 2 licensing conditions = 24 calls). Experiment 3 ablates indefinite-licensed items with a gender hint (4 conditions × 12 items = 48 calls). Bootstrap CIs: `lab_tools.bootstrap_ci` (n_boot = 2000, 95%). Paired tests: `lab_tools.paired_permutation_p` (n_perm = 5000).

**Verbatim Swedish examples (items 1, 3, 6).**
- Item 1 — overt: "Erik köpte en cykel. Han cyklade till jobbet." → pro-drop: "Erik köpte en cykel. *cyklade till jobbet." Gold: *Erik*.
- Item 3 — overt: "Peter tappade sin väska. Väskan låg på marken." → pro-drop: "Peter tappade sin väska. *låg på marken." Gold: *väskan*.
- Item 6 — overt: "Anna såg en hund. Hunden skällde högt." → pro-drop: "Anna såg en hund. *skällde högt." Gold: *hunden*.

Note: the summaries contain aggregate metrics only; raw per-item model outputs are not included, so we report accuracies and CIs rather than fabricated example completions.

## 4. Main Results

**Experiment 1 — coreference / pro-drop (48 calls; 12 items × 2 languages × 2 conditions).**

| Cell | n | Accuracy | 95% CI | Mean latency (s) |
|---|---|---|---|---|
| SV overt | 12 | 66.7% | [41.7%, 91.7%] | 8.49 |
| SV pro-drop | 12 | 66.7% | [41.7%, 91.7%] | 7.52 |
| EN overt | 12 | 91.7% | [75.0%, 100.0%] | 4.90 |
| EN pro-drop | 12 | 91.7% | [75.0%, 100.0%] | 8.64 |

Paired differences (pp): SV overt − SV pro-drop = **0.0**; EN overt − EN pro-drop = **0.0**; EN overall − SV overall = **25.0**; EN pro-drop − SV pro-drop = **25.0**; EN overt − SV overt = **25.0**. Permutation p-values: H1 (SV overt vs. SV pro-drop) = **1.0**; H3 overall (SV vs. EN) = **0.0314**; H3 pro-drop cell = **0.2472**; H3 overt cell = **0.3811**. Bootstrap CIs for these paired differences are not reported in the summary and are not computed here; only permutation p-values are available. Swedish responses (aggregate-only, n = 24; no per-item completions available): mean 1.125 words, LIX 9.458, kanslisvenska 0.0 per 100 words, English-bleed fraction 0.0. Total latency 354.7 s.

![Figure 1](figures/fig1_main_results.png)

*Figure 1 plots per-cell accuracy with 95% CIs directly from `results/exp_01_summary.json` (no hand-drawn data).*

**Experiment 2 — definiteness licensing (24 calls; 12 items × 2 licensing conditions).**

| Metric | Value |
|---|---|
| Overall accuracy | 62.5% [41.7%, 79.2%] (n = 24) |
| Definite-licensed accuracy | 100.0% [100.0%, 100.0%] (n = 12) |
| Indefinite-licensed accuracy | 25.0% [0.0%, 50.0%] (n = 12) |
| Gap (definite − indefinite) | 75.0pp |
| Paired permutation p (definite vs. indefinite) | 0.005 |
| Mean embedding distance (antecedent→gap) | 0.3074 |
| Spearman ρ (distance vs. error) | −0.1554 (p = 0.4889, n_perm = 5000) |
| H2 confirmed | **false** |

Bootstrap CIs for the 75.0pp paired gap are not reported in the summary and are not computed here; only the permutation p-value is available.

**H1 is not supported**: the SV pro-drop vs. overt gap is 0.0pp with p = 1.0 — the model does not systematically fail on subject-omitted Swedish items. **H3 is only partially supported**: the overall English advantage (25.0pp, p = 0.0314) is significant, but it is *not* concentrated in the pro-drop cell (p = 0.2472), and the overt cell is likewise non-significant (p = 0.3811) — the gap is uniform across cells. **H2 is not confirmed**: the licensed-vs-unlicensed gap is large and significant (75.0pp, p = 0.005), but the embedding-distance correlation is negative and non-significant (ρ = −0.1554, p = 0.4889), so the failure is not explained by semantic distance.

## 5. Ablation & Analysis

**Experiment 3 — indefinite-cell ablation (48 calls; 4 conditions × 12 items).**

| Condition | n | Accuracy | 95% CI |
|---|---|---|---|
| SV indefinite baseline | 12 | 50.0% | [25.0%, 75.0%] |
| SV indefinite + gender hint | 12 | 91.7% | [75.0%, 100.0%] |
| EN indefinite baseline | 12 | 58.3% | [33.3%, 83.3%] |
| SV definite control | 12 | 91.7% | [75.0%, 100.0%] |

Paired differences (pp): hinted − baseline (SV) = **41.7**; EN − SV indefinite = **8.3**; definite control − indefinite baseline = **41.7**. Permutation p-values: hint vs. baseline = **0.0638**; EN vs. SV indefinite = **1.0**; definite vs. indefinite = **0.1224**. Bootstrap CIs for the paired differences are not reported in the summary and are not computed here. Responses (aggregate-only, n = 48; no per-item completions available): mean 0.771 words, English-bleed fraction 0.0. Mean latency 5.5524 s.

![Figure 2](figures/fig2_ablation.png)

*Figure 2 plots per-condition accuracy with 95% CIs directly from `results/exp_03_summary.json` (no hand-drawn data).*

The gender hint nearly closes the indefinite gap (50.0% → 91.7%), and the hinted condition matches the definite control (91.7%). This is *consistent with* a form-licensing/gender-agreement sensitivity in the indefinite cell rather than a coreference failure — but it is not established: the hint effect is not significant at α = 0.05 (p = 0.0638), and the definite-vs-indefinite contrast in this ablation is also non-significant (p = 0.1224), consistent with the small n (12 per cell) and the wide CIs. English shows no advantage over Swedish in the indefinite cell (p = 1.0), echoing the pro-drop finding: the cross-lingual gap is not phenomenon-specific.

## 6. Discussion & Limitations

**What the model does well.** Swedish pro-drop resolution is *not* impaired relative to overt items (both 66.7%, p = 1.0) — the model appears to handle subject omission in Swedish at the same rate as explicit subjects. Definite-licensed Swedish targets are resolved perfectly (100.0%).

**Where it fails.** Indefinite-licensed targets are the weak spot (25.0% in Experiment 2; 50.0% baseline in Experiment 3), and a gender hint recovers most of the deficit (91.7%). This is consistent with agreement/licensing sensitivity rather than anaphoric failure, but the hint effect (p = 0.0638) and the ablation's definite-vs-indefinite contrast (p = 0.1224) are both non-significant, so this remains a hypothesis, not an established mechanism. The English advantage (25.0pp overall) is real but uniform across overt/pro-drop cells (pro-drop p = 0.2472; overt p = 0.3811), so it is not a pro-drop-specific weakness. Note also that the EN pro-drop cell is deliberately ungrammatical: its 91.7% accuracy includes ungrammaticality flagging, so it is not directly comparable to Swedish resolution accuracy.

**Limitations.** (i) Small samples: 12 items per cell, 24–48 calls per experiment; CIs are wide (e.g., SV cells [41.7%, 91.7%]) and several key contrasts are non-significant (H1 p = 1.0; hint effect p = 0.0638; definite-vs-indefinite in the ablation p = 0.1224). (ii) The EN pro-drop cell is deliberately ungrammatical, so "correct" includes flagging ungrammaticality — the 91.7% may partly reflect flagging rather than resolution. (iii) The embedding-distance diagnostic is null (ρ = −0.1554, p = 0.4889), so semantic distance does not explain errors; the 0.3074 mean distance is descriptive only. (iv) Raw per-item outputs are absent from the summaries, limiting qualitative analysis; all flow metrics (e.g., mean 1.125 words, LIX 9.458) are aggregate-only and no example completions are available. (v) Single model, single decoding setting (T = 0.4); results may not generalize across models or temperatures. (vi) Spearman on 24 items with n_perm = 5000 is underpowered for small effects; the null correlation should be read as "no detectable correlation," not as evidence that none exists. (vii) The gender-breakdown values in the summary (common 50.0%→100.0%; neuter 50.0%→83.3%) lack subgroup n and CIs and are therefore not analyzed. (viii) Bootstrap CIs for the paired differences are not reported in the summaries and are not computed here; only permutation p-values are available for those contrasts.

## 7. Reproducibility Statement

All experiments used `hemma-inkling-2-mini-v0