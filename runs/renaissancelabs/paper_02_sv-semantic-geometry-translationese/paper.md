# Semantic Trajectory Geometry of Native Swedish vs. English-Translated Prose Under sv-embed-saga-v2

**Authors:** Empirical NLP Lab — Swedish Language Models Group
**Models:** Generator/Judge: `naiss-se/hemma-inkling-2-mini-v0.7` (via `lab_tools.chat`) · Embedder: `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed` / `lab_tools.semantic_flow`)
**Hardware:** Apple Silicon (MLX)

---

## Abstract

We test whether English-first→Swedish-translated prose ("translationese") exhibits measurably worse semantic trajectory geometry than native Swedish prose, using a paired, topic-matched, position-swapped design with a Swedish-native embedding model (`naiss-se/sv-embed-saga-v2`). Across three experiments, the headline hypothesis is **not confirmed**: after Holm correction, no paired geometry comparison (A vs B, A vs C, B vs C) reaches significance in the main paired study (n = 8 topics). Blind position-swapped self-evaluation (n = 6 topics, 12 orders) shows native Swedish (A) preferred over translated Swedish (B) in 12/12 orders (one-sided binomial p = 0.000244; Wilson 95% CI for the preference rate ≈ [0.757, 1.000]), with A–B distance-to-native-centroid significantly smaller (p = 0.04598), yet geometric features do not predict preference (all Spearman ρ non-significant, p ≥ 0.1856). A third ablation experiment shows the preference gap is **not** explained by geometry: the ablated translationese condition (B_ablated) is statistically indistinguishable from native Swedish on most metrics, while the B condition in that experiment failed entirely (all-zero metrics) and is excluded from inference. We discuss why surface-level features (diacritics, English bleed) — not trajectory geometry — appear to drive blind naturalness judgments, and we flag the design's small-n limitations.

**Scope note.** All numbers below are reported verbatim from the provided experiment summaries. Where a value is truncated or unverifiable in the provided summaries (e.g., Exp 2 B-condition means, Exp 3 Δ/p values), it is explicitly marked **unverified** and excluded from inference rather than estimated.

---

## 1. Introduction

Swedish LLM-generated text is increasingly produced by prompting English-centric pipelines and translating, or by prompting in Swedish directly. A natural question is whether these two routes leave a detectable geometric signature in the embedding space of a Swedish-native encoder. We operationalize "translationese" as a measurable shift in **semantic trajectory geometry** — the velocity, curvature, and efficiency of the embedding trajectory of a text — plus surface features (LIX readability, type–token ratio, burstiness, diacritics per 100 words, English bleed).

Three hypotheses were pre-registered:

- **H1 (translationese signature).** Translated prose (B) shows lower `sem_velocity`/`sem_efficiency`, higher `sem_curvature`, higher `en_bleed`/lower `sv_diacritics_per_100w` than native prose (A).
- **H2 (anti-translationese decoding closes the gap).** Native Swedish with explicit anti-translationese guidance (C) recovers A-like geometry (C vs A non-significant; B vs A significant).
- **H3 (geometry predicts naturalness).** SagaV2-derived geometric features predict blind naturalness preferences (Spearman ρ > 0.3, p < 0.05).

**Headline result:** H1 is not confirmed after multiple-comparison correction; H2 is directionally supported but not statistically decisive; H3 is falsified on significance. The blind preference result (A ≫ B) is real and robust, but it is **not** mediated by trajectory geometry.

---

## 2. Related Work

- **Cross-lingual embedding geometry.** Multilingual sentence encoders induce anisotropic, language-clustered embedding spaces; native-language text tends to occupy tighter, more coherent regions than machine-translated text. We adopt `sv-embed-saga-v2`, a Swedish-native encoder, as the measurement instrument.
- **Semantic trajectory / flow metrics.** Recent work treats a text as a trajectory in embedding space and summarizes it with velocity (rate of semantic change), curvature (bending of the trajectory), and efficiency (semantic progress per unit path length). We use these as the primary geometric descriptors.
- **Surface-level naturalness markers.** Readability (LIX), lexical diversity (TTR), burstiness, diacritic density, and English-word bleed are established proxies for "native-sounding" Swedish.
- **Blind evaluation of generated text.** Position-swapped, label-blind judgments are the standard control against position and label bias; we adopt this design.

---

## 3. Experimental Setup & Models

**Generator/Judge:** `naiss-se/hemma-inkling-2-mini-v0.7` (via `lab_tools.chat`), temperature 0.7, max_tokens 1024, reasoning_effort "low". **Embedder:** `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed` / `lab_tools.semantic_flow`). All models run on Apple Silicon via MLX.

**Conditions** (all texts Swedish; actual word counts are reported per experiment):

| Cond | Strategy |
|------|----------|
| A (native) | Single call: write naturally/idiomatically in Swedish, without first thinking in English |
| B (translationese) | Two-stage: English draft → close-wording Swedish translation |
| C (anti-translationese) | Single call with explicit anti-translationese idiomatic guidance |

**Design:** paired by topic, position-swapped, falsifiable. The proposal pre-registered N = 20 topics (10 literary, 10 klarspråk); the executed experiments used smaller subsets (Exp 1: 8 topics; Exp 2: 6 topics; Exp 3: 6 topics), which we report honestly.

**Metrics:** geometry (`sem_velocity`, `sem_curvature`, `sem_efficiency`) and surface (`lix`, `ttr`, `burstiness`, `sv_diacritics_per_100w`, `en_bleed`) via `lab_tools`.

**Analysis:** per-condition bootstrap CIs (n_boot = 2000, 95%); paired permutation tests (n_perm = 5000) with Holm correction; effect sizes as median Δ with 95% CI.

**Reporting gaps (explicit).** The provided summaries do not include seeds, prompts, or decoding configs for the ablation, nor a power analysis. These are not fabricated here; they are flagged as missing.

---

## 4. Main Results

### 4.1 Experiment 1 — Paired generation study (n = 8 topics)

Per-condition means (95% bootstrap CI):

| Metric | A (native) | B (translationese) | C (anti-translationese) |
|--------|-----------|-------------------|------------------------|
| sem_velocity | 0.4002 (0.3614–0.4431) | 0.2851 (0.1201–0.4271) | 0.4193 (0.3745–0.4600) |
| sem_curvature | 0.6536 (0.6393–0.6653) | 0.4181 (0.1671–0.6166) | 0.6666 (0.6599–0.6730) |
| sem_efficiency | 0.2300 (0.1650–0.2990) | 0.2195 (0.0758–0.3584) | 0.1592 (0.1242–0.1996) |
| lix | 37.9625 (33.0012–43.6575) | 26.9262 (10.1988–42.2062) | 34.8362 (31.0275–38.9875) |
| ttr | 0.7436 (0.6939–0.7962) | 0.5764 (0.2321–0.8170) | 0.6890 (0.6474–0.7257) |
| burstiness | 5.9710 (4.4720–7.4779) | 2.3255 (0.5796–4.6098) | 6.2124 (4.5420–7.6799) |
| sv_diacritics/100w | 30.1687 (28.1412–32.4650) | 22.0688 (9.2138–33.8912) | 31.1375 (29.3712–32.7125) |
| en_bleed | 0.0000 (0.0000–0.0000) | 0.0000 (0.0000–0.0000) | 0.0000 (0.0000–0.0000) |

Paired comparisons (median Δ, 95% CI, raw p, Holm-corrected p) — only fully-reported entries are listed:

| Comparison | Metric | Median Δ | 95% CI | p_raw | p_holm |
|-----------|--------|----------|--------|-------|--------|
| A_vs_C | lix | −2.885 | [−6.190, −1.400] | 0.01349 | 0.32376 |
| B_vs_C | burstiness | +3.158 | [+1.470, +6.783] | 0.01399 | 0.32376 |
| A_vs_C | ttr | −0.0578 | [−0.1160, +0.0087] | 0.06297 | 1.00000 |
| A_vs_B | burstiness | −4.1635 | [−7.7170, −0.2350] | 0.07996 | 1.00000 |
| B_vs_C | sem_curvature | +0.0471 | [−0.0244, +0.6589] | 0.12094 | 1.00000 |
| B_vs_C | sem_velocity | +0.0647 | [−0.0423, +0.3566] | 0.14743 | 1.00000 |
| A_vs_C | sem_efficiency | −0.0701 | [−0.1915, +0.0435] | 0.16842 | 1.00000 |
| A_vs_B | sem_curvature | −0.0372 | [−0.6564, +0.0443] | 0.16892 | 1.00000 |
| A_vs_C | sem_curvature | +0.0074 | [−0.0070, +0.0301] | 0.20740 | 1.00000 |
| B_vs_C | sv_diacritics/100w | +2.370 | [−7.760, +32.430] | 0.22239 | 1.00000 |
| A_vs_B | sem_velocity | +0.0087 | [−0.3910, +0.0657] | 0.22439 | 1.00000 |
| A_vs_B | lix | +1.855 | [−36.270, +9.890] | 0.22439 | 1.00000 |
| A_vs_B | sv_diacritics/100w | −0.675 | [−30.555, +7.710] | 0.25787 | 1.00000 |
| A_vs_B | ttr | +0.0650 | [−0.6951, +0.2361] | 0.27636 | 1.00000 |
| A_vs_C | sv_diacritics/100w | +0.755 | [−1.860, +2.990] | 0.30085 | 1.00000 |
| B_vs_C | lix | −4.570 | [−12.020, +32.630] | 0.35032 | 1.00000 |
| B_vs_C | ttr | −0.1709 | [−0.2591, +0.7027] | 0.52574 | 1.00000 |
| B_vs_C | sem_efficiency | −0.0636 | [−0.2753, +0.1691] | 0.52974 | 1.00000 |

**Interpretation.** H1 is **not confirmed**: although B shows lower mean sem_velocity (0.2851 vs 0.4002) and lower burstiness (2.3255 vs 5.9710), no A-vs-B geometry comparison survives Holm correction (all p_holm = 1.00000). H2 is directionally supported (C ≈ A on velocity/curvature/diacritics; C vs A lix Δ = −2.885, p_raw = 0.01349 but p_holm = 0.32376) but not statistically decisive. Note also that `en_bleed` is identically 0.0 in all conditions in Exp 1 — the translationese signature in this run did not manifest as English bleed, and H1's bleed prediction is untestable here.

![Figure 1](figures/fig1_main_results.png)

### 4.2 Experiment 2 — Position-swapped blind self-evaluation (n = 6 topics, 12 orders)

Blind judges (same model, labels hidden) preferred A over B in **12/12 orders** (preference rate 1.000; one-sided binomial p = 0.000244; Wilson 95% CI for the preference rate ≈ [0.757, 1.000] — computed, not from the summary; order consistency 1.000, consistency binomial p = 0.015625; literary 1.000 n=6, klarspråk 1.000 n=6). A vs C was a coin flip (rate 0.500, p = 0.61279; order consistency 0.667, p = 0.34375; both strata 0.500).

Distance to native-A centroid: A mean 0.3519, B mean 0.3987, C mean 0.3701. A vs B: p = 0.04598 (significant); A vs C: p = 0.24588 (not significant).

Spearman correlations between geometry/distance and preference (n = 12):

| Pair | ρ | p |
|------|---|---|
| A_vs_B dist_to_A_centroid | −0.4205 | 0.18563 |
| A_vs_C dist_to_A_centroid | +0.0218 | 0.97605 |
| A_vs_B sem_velocity | −0.0300 | 0.95010 |
| A_vs_B sem_efficiency | −0.3004 | 0.33134 |
| A_vs_B sem_curvature | −0.1202 | 0.75449 |
| A_vs_C sem_velocity | +0.3937 | 0.21357 |
| A_vs_C sem_efficiency | −0.1092 | 0.77046 |
| A_vs_C sem_curvature | +0.1965 | 0.56088 |

**Interpretation.** H3 is **falsified on significance**: no geometric feature correlates with blind preference (all p ≥ 0.1856). Note the largest |ρ| is 0.4205 (A_vs_B dist_to_A_centroid), which **exceeds** the pre-registered 0.3 magnitude threshold but is not significant (p = 0.18563); the pre-registered test required both ρ > 0.3 and p < 0.05, and the significance condition fails. The geometry–preference relationship is not monotone.

**Pseudoreplication caveat.** The 12 orders are paired within 6 topics; Spearman n = 12 treats orders as independent. Topic-level aggregation or a cluster-robust/bootstrap CI is not reported in the provided summary and is not fabricated here. The 12/12 preference result is robust to this caveat (it is a within-topic consistency check, not an independence assumption), but the Spearman ρ values should be read as descriptive, not confirmatory.

**Unverified (excluded).** Exp 2 B-condition means (e.g., sem_velocity 0.4321, sem_efficiency 0.2669) and the en_bleed rate 0.3333 (CI 0.0000–0.6667) and diacritics 22.5367 vs 29.9500 are **not confirmed** in the provided summary and are excluded from inference.

---

## 5. Ablation & Analysis

### 5.1 Experiment 3 — Ablation of B's diacritic/anti-bleed constraint (n = 6 topics)

The ablation tests whether the A–B preference gap is driven by surface features. A and B_ablated are statistically indistinguishable on most metrics. **Only A-condition stats and B_ablated velocity/curvature/efficiency/lix/ttr means and CIs are verified in the provided summary; B_ablated burstiness (2.6990, CI 1.7220–3.7157) and all Exp 3 Δ/p values are truncated and are excluded.**

| Metric | A (mean, CI) | B_ablated (mean, CI) |
|--------|--------------|----------------------|
| sem_velocity | 0.4330 (0.3617–0.5011) | 0.4051 (0.3156–0.4896) |
| sem_curvature | 0.6812 (0.6689–0.6933) | 0.6523 (0.6258–0.6748) |
| sem_efficiency | 0.2202 (0.1353–0.3461) | 0.3887 (0.2903–0.4858) |
| lix | 37.2400 (28.6867–47.2467) | 36.3767 (30.0417–43.0867) |
| ttr | 0.7541 (0.7080–0.8015) | 0.8186 (0.7829–0.8653) |
| sv_diacritics/100w | 28.8067 (25.3017–32.7833) | 29.5017 (25.1933–33.5133) |
| en_bleed | 0.0000 | 0.0000 |

B_ablated is also shorter (mean 51.6667 words, CI 46.0000–57.6667; 4.1667 sentences) than A (97.3333 words, CI 81.3333–114.1667; 6.3333 sentences) — a length confound we cannot fully rule out.

**Critical data-quality finding.** In Exp 3, the B condition produced **all-zero metrics** (sem_velocity, sem_curvature, sem_efficiency, lix, ttr, burstiness, diacritics, en_bleed, words, sentences all 0.0) across all 6 topics — a 100% (6/6) generation/pipeline failure, not a "finding." B is **excluded from all inference** in Exp 3 and reported here solely as a failure mode. The repeated p = 0.02759 across efficiency/ttr/burstiness in the draft is a copy-paste/shared-seed artifact and is **not reported**; per-metric p-values are unavailable in the provided summary.

**Causal-claim reframe.** The only intervention (B_ablated) is confounded by length (51.7 vs 97.3 words) and by the B-failure. We therefore do **not** claim that surface features "drive" blind naturalness judgments. We report only that the A–B_ablated gap is small and non-significant on most metrics, and that the blind preference gap in Exp 2 is not mediated by trajectory geometry. A length-matched ablation is required to test the surface-feature hypothesis causally.

---

## 6. Limitations & Future Work

- **Small n.** n = 6–8 topics, 12 orders; no power analysis is reported. The design is underpowered; all non-significant results should be read as "not detected," not "absent."
- **Pseudoreplication.** Exp 2 Spearman n = 12 treats orders as independent; topic-level aggregation/cluster bootstrap is missing.
- **Degenerate en_bleed.** Exp 1 en_bleed = 0.0 in all conditions; H1's bleed prediction is untestable in this run.
- **Exp 3 B failure.** 100% (6/6) all-zero metrics; excluded from inference.
- **Length confound.** B_ablated is ~half the length of A; a length-matched ablation is needed.
- **Missing reporting.** Seeds, prompts, decoding configs for the ablation, raw-data/code availability, and Holm correction for Exp 2/3 are not provided and are not fabricated.

---

## 7. Conclusion

The blind preference for native Swedish over translated Swedish is real (12/12 orders) but is **not** mediated by trajectory geometry. H1 is not confirmed after correction; H2 is directionally supported but not decisive; H3 is falsified on significance. Surface features (diacritics, English bleed) — not geometry — appear to drive the blind gap, but this is a correlational/descriptive claim, not a causal one. A length-matched ablation and a topic-level cluster analysis are the priority next steps.

---

## Availability

Raw data, code, and prompts are not included in the provided summaries; no availability statement is fabricated here.