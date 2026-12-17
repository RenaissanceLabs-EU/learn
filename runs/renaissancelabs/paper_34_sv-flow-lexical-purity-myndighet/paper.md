# Lexical Integrity and Morphology Stability in High-Flow Swedish Myndighet Generation

**Abstract**

We evaluate two released Swedish public-service language models, `naiss-se/hemma-gemma-4-12b-v0.8-flow` and `naiss-se/hemma-gemma-4-12b-v0.7`, across decoding temperatures T ∈ {0.1, 0.4, 0.7, 0.9} on Swedish bureaucratic (“myndighet”) prompts, using `naiss-se/sv-embed-saga-v2` (Apple Silicon MLX) for semantic-space analysis. We measure lexical/morphological purity (English bleed, kanslisvenska density, diacritic use, LIX, lexical diversity) against stylistic flow (semantic velocity, efficiency, curvature). Across all cells, English bleed was exactly 0.0; purity and flow differences between the two models were small and non-significant at every temperature (all paired p-values > 0.05). The purity-vs-flow instruction ablation shows a small, non-significant flow difference for purity-instructed prompts at T=0.7 (mean diff 0.0422, p=0.0566). All results are automatic, descriptive, exploratory, and small-sample; no multiplicity correction is reported in the summaries, and no causal instruction effect is claimed.

---

## 1. Introduction

Swedish public-service writing (“myndighetstext”) demands a delicate balance: texts must remain lexically and morphologically Swedish — free of English calques, non-Swedish neologisms, and invalid compounds — while remaining readable and stylistically flowing. Recently released high-flow variants of Swedish instruction models raise the question of whether increased stylistic fluency is purchased at the cost of lexical integrity. This paper asks: **across decoding temperatures (T=0.1, 0.4, 0.7, 0.9) on Swedish bureaucratic and public-service prompts, what is the trade-off between lexical/morphological purity and stylistic flow in `hemma-gemma-4-12b-v0.8-flow` vs `hemma-gemma-4-12b-v0.7`?**

We treat both models strictly as released black-box endpoints. All reported numbers come verbatim from the accompanying experiment summaries (`exp_01_summary.json`, `exp_02_summary.json`, `exp_03_summary.json`).

## 2. Related Work

Prior work on Swedish text generation has examined readability (LIX), lexical diversity (TTR), and bureaucratic register (“kanslisvenska”) as separate axes. Semantic-space analyses using Swedish sentence embeddings have shown that stylistic flow correlates with smooth semantic trajectories. However, few studies jointly measure lexical purity and flow under controlled decoding conditions, and none directly compare a “high-flow” variant against a baseline at matched temperatures on myndighet prompts. Our study fills this gap, with the caveat that all results are descriptive, automatic, and small-sample.

## 3. Experimental Setup & Models

**Models (as released, black-box):**
- `naiss-se/hemma-gemma-4-12b-v0.8-flow` (high-flow variant)
- `naiss-se/hemma-gemma-4-12b-v0.7` (baseline)

**Embedding model:** `naiss-se/sv-embed-saga-v2`, run on Apple Silicon via MLX.

**Decoding:** T ∈ {0.1, 0.4, 0.7, 0.9}. The summaries do not report max tokens, sampling seeds, prompt text, or any decoding configuration beyond temperature; these are not assumed here.

**Prompt sets:**
- Exp 1: 4 Swedish bureaucratic prompts (n=4 per cell).
- Exp 2: 7 Swedish bureaucratic/public-service prompts (n=7 per cell).
- Exp 3: 5 prompts, purity-instructed vs flow-instructed conditions, v0.8-flow only (n=5 per cell).

**Metrics:** English bleed rate; kanslisvenska per 100 words; LIX; TTR; Swedish diacritics per 100 words; semantic velocity, efficiency, curvature (from `sv-embed-saga-v2` trajectories); composite purity and flow scores (Exp 2).

**English-bleed detector:** the provided summaries do not document the detector, its lexicon/rules, or its sensitivity. We therefore report English bleed as a floor effect only: 0.0 is not evidence of perfect purity and may reflect false negatives, limited lexical coverage, or prompt-set narrowness.

## 4. Main Results

### 4.1 Exp 1 — Per-cell metrics (n=4 prompts)

| Model | T | Kanslisvenska/100w | LIX | TTR | Diacritics/100w | Sem. velocity | Sem. efficiency | Sem. curvature |
|---|---|---|---|---|---|---|---|---|
| v0.8-flow | 0.1 | 0.805 (0.2125–1.5325) | 49.13 (38.115–56.510) | 0.6183 (0.5527–0.6912) | 32.85 (27.7875–39.6425) | 0.406 (0.3508–0.4693) | 0.0878 (0.0794–0.0997) | 0.6531 (0.6453–0.6652) |
| v0.8-flow | 0.4 | 0.2825 (0.0000–0.5650) | 51.81 (40.740–58.740) | 0.6298 (0.5762–0.6887) | 36.93 (29.1575–45.7425) | 0.4272 (0.3664–0.4879) | 0.0996 (0.0747–0.1245) | 0.6529 (0.6339–0.6683) |
| v0.8-flow | 0.7 | 0.295 (0.0000–0.5900) | 50.835 (39.005–58.965) | 0.6119 (0.5388–0.6703) | 34.6825 (28.2825–40.3050) | 0.3967 (0.3332–0.4602) | 0.1018 (0.0795–0.1182) | 0.6484 (0.6340–0.6628) |
| v0.8-flow | 0.9 | 0.5325 (0.1300–0.9825) | 53.145 (38.935–63.430) | 0.6400 (0.5845–0.6954) | 34.49 (31.0275–40.0325) | 0.3869 (0.3132–0.4606) | 0.1115 (0.0787–0.1432) | 0.6422 (0.6282–0.6569) |
| v0.7 | 0.1 | 0.245 (0.0000–0.4900) | 49.985 (37.725–59.160) | 0.5805 (0.5464–0.6382) | 38.5025 (31.9475–44.5450) | 0.4247 (0.3582–0.4856) | 0.0822 (0.0751–0.0896) | 0.6575 (0.6454–0.6672) |
| v0.7 | 0.4 | 0.585 (0.0000–1.3725) | 45.2975 (36.8725–51.600) | 0.5843 (0.5328–0.6403) | 36.9775 (31.3200–42.6525) | 0.4293 (0.3934–0.4754) | 0.0824 (0.0723–0.0954) | 0.6566 (0.6552–0.6589) |
| v0.7 | 0.7 | 0.1575 (0.0000–0.4725) | 49.2825 (39.7875–57.635) | 0.6189 (0.5560–0.6854) | 37.8975 (32.6925–42.1050) | 0.4353 (0.3725–0.5287) | 0.1023 (0.0832–0.1321) | 0.6653 (0.6572–0.6735) |
| v0.7 | 0.9 | 0.170 (0.0000–0.5100) | 54.750 (44.130–62.420) | 0.5978 (0.5395–0.6420) | 35.745 (30.4500–42.7100) | 0.4229 (0.3473–0.5032) | 0.1051 (0.0811–0.1346) | 0.6561 (0.6326–0.6795) |

**English bleed rate: 0.0 in every cell of both models and all temperatures** (n=4, mean 0.0, std 0.0, CI [0.0, 0.0]). This is a floor effect, not evidence of perfect purity — see Limitations.

**Paired differences (v0.8 − v0.7), Exp 1:**

| T | Δ sem. velocity | p | Δ sem. efficiency | p | Δ kanslisvenska | p | Δ en bleed | p |
|---|---|---|---|---|---|---|---|---|
| 0.1 | −0.0187 | 0.257 | +0.0056 | 0.5123 | +0.5600 | 0.2406 | 0.0 | 1.0 |
| 0.4 | −0.0021 | 0.879 | +0.0172 | 0.2406 | −0.3025 | 1.0 | 0.0 | 1.0 |
| 0.7 | −0.0386 | 0.2406 | −0.0004 | 1.0 | +0.1375 | 0.4923 | 0.0 | 1.0 |
| 0.9 | −0.0360 | 0.4919 | +0.0065 | 0.878 | +0.3625 | 0.2406 | 0.0 | 1.0 |

No paired difference reaches significance (all p > 0.05). Paired-difference CIs/effect-size intervals are not provided in the summaries and are not estimated here.

### 4.2 Exp 2 — Purity vs flow (n=7 prompts)

| Model | T | Purity (mean, CI) | Flow (mean, CI) | Kanslisvenska/100w | LIX |
|---|---|---|---|---|---|
| v0.8-flow | 0.1 | 0.9701 (0.9493–0.9890) | 0.4958 (0.4568–0.5410) | 0.2986 (0.1100–0.5086) | 48.4529 (45.5943–51.2371) |
| v0.8-flow | 0.4 | 0.9710 (0.9450–0.9939) | 0.4941 (0.4498–0.5392) | 0.2900 (0.0614–0.5500) | 47.5400 (44.7214–50.5457) |
| v0.8-flow | 0.7 | 0.9636 (0.9170–1.0000) | 0.4794 (0.4330–0.5317) | 0.3643 (0.0000–0.8300) | 50.4300 (47.5857–53.7643) |
| v0.8-flow | 0.9 | 0.9833 (0.9616–1.0000) | 0.4928 (0.4485–0.5423) | 0.1671 (0.0000–0.3843) | 49.4514 (46.6500–51.9429) |
| v0.7 | 0.1 | 0.9720 (0.9464–0.9939) | 0.4711 (0.4335–0.5258) | 0.2800 (0.0614–0.5357) | 47.8357 (45.4771–49.5600) |
| v0.7 | 0.4 | 0.9509 (0.9079–0.9873) | 0.4957 (0.4591–0.5543) | 0.4914 (0.1271–0.9300) | 51.4471 (49.2357–53.8600) |
| v0.7 | 0.7 | 0.9693 (0.9371–0.9944) | 0.4662 (0.4343–0.5042) | 0.3071 (0.0557–0.6771) | 47.9814 (43.8314–51.0757) |
| v0.7 | 0.9 | 0.9836 (0.9636–1.0000) | 0.4887 (0.4372–0.5401) | 0.1643 (0.0000–0.3643) | 49.5486 (45.5057–52.6986) |

**Paired differences (v0.8 − v0.7), Exp 2:**

| T | Δ purity | p | Δ flow | p |
|---|---|---|---|---|
| 0.1 | −0.0019 | 0.6193 | +0.0247 | 0.0654 |
| 0.4 | +0.0201 | 0.2521 | −0.0016 | 0.9666 |
| 0.7 | −0.0057 | 0.7507 | +0.0132 | 0.3991 |
| 0.9 | −0.0003 | 1.0 | +0.0041 | 0.9108 |

The closest-to-significant result is the T=0.1 flow difference (+0.0247, p=0.0654), still not significant at α=0.05 and fragile under multiplicity. Paired-difference CIs/effect-size intervals are not provided in the summaries and are not estimated here.

![Figure 1](figures/fig1_main_results.png)

## 5. Ablation & Analysis

Exp 3 (v0.8-flow, purity-instructed vs flow-instructed, n=5):

| Condition | T | Purity | Flow | Kanslisvenska/100w | Sem. velocity | Sem. efficiency |
|---|---|---|---|---|---|---|
| purity | 0.1 | 1.000 (1.000–1.000) | 0.3039 (0.2588–0.3593) | 0.000 (0.000–0.000) | 0.4518 (0.4109–0.4939) | 0.1560 (0.1072–0.2237) |
| purity | 0.4 | 1.000 (1.000–1.000) | 0.3019 (0.2626–0.3514) | 0.000 (0.000–0.000) | 0.4472 (0.4039–0.4891) | 0.1566 (0.1108–0.2322) |
| purity | 0.7 | 0.986 (0.958–1.000) | 0.3130 (0.2834–0.3594) | 0.140 (0.000–0.420) | 0.4691 (0.4425–0.4939) | 0.1568 (0.1120–0.2290) |
| purity | 0.9 | 0.9916 (0.9748–1.000) | 0.2940 (0.2633–0.3438) | 0.084 (0.000–0.252) | 0.4385 (0.3990–0.4705) | 0.1495 (0.0969–0.2280) |
| flow | 0.1 | 0.9912 (0.9736–1.000) | 0.2838 (0.2731–0.2946) | 0.088 (0.000–0.264) | 0.5043 (0.4854–0.5232) | 0.0633 (0.0563–0.0710) |
| flow | 0.4 | 1.000 (1.000–1.000) | 0.2832 (0.2601–0.3027) | 0.000 (0.000–0.000) | 0.4963 (0.4531–0.5309) | 0.0701 (0.0604–0.0814) |
| flow | 0.7 | 1.000 (1.000–1.000) | 0.2708 (0.2609–0.2813) | 0.000 (0.000–0.000) | 0.4778 (0.4602–0.4989) | 0.0638 (0.0613–0.0678) |
| flow | 0.9 | 1.000 (1.000–1.000) | 0.2805 (0.2712–0.2875) | 0.000 (0.000–0.000) | 0.4931 (0.4726–0.5094) | 0.0680 (0.0643–0.0716) |

**Paired differences (purity − flow), Exp 3:**

| T | Δ purity | p | Δ flow | p |
|---|---|---|---|---|
| 0.1 | +0.0088 | 1.0 | +0.0201 | 0.6733 |
| 0.4 | 0.0000 | 1.0 | +0.0187 | 0.5547 |
| 0.7 | −0.0140 | 1.0 | +0.0422 | 0.0566 |
| 0.9 | −0.0084 | 1.0 | +0.0134 | 0.9422 |

Descriptively, purity-instructed cells show higher composite flow and higher semantic efficiency than flow-instructed cells, while flow-instructed cells show higher semantic velocity; however, no paired tests for velocity or efficiency are provided in the summaries, so this is not a tested “inverted-U” pattern and no such claim is made. The T=0.7 flow difference (+0.0422, p=0.0566) is suggestive only, not significant at α=0.05, and is fragile under multiplicity. Paired-difference CIs/effect-size intervals are not provided in the summaries and are not estimated here.

![Figure 2](figures/fig2_ablation.png)

## 6. Discussion & Limitations

**Main finding.** No significant purity–flow trade-off is detectable between the two models or across temperatures. English bleed is identically zero everywhere; purity and flow differences between v0.8-flow and v0.7 are small and non-significant (all p > 0.05). The high-flow variant does not demonstrably sacrifice lexical integrity on these prompts; this is a “not detected” statement, not a proof of no trade-off.

**Why the null?** (i) Small samples (n=4–7) yield wide CIs and low power; (ii) the prompt set may be too narrow — all prompts are myndighet-style, so English calques may simply not arise; (iii) the composite purity metric may saturate near 1.0, compressing variance; (iv) the zero English-bleed rate likely reflects both model behavior and the limited lexical-detection sensitivity of the evaluation.

**Multiplicity and power.** Dozens of paired tests are reported across temperatures and metrics. No FDR/Bonferroni correction is provided in the summaries, so all p-values are exploratory; the two near-significant results (Exp 2 T=0.1 flow, p=0.0654; Exp 3 T=0.7 flow, p=0.0566) are especially fragile. No power analysis or minimum detectable effect is reported in the summaries; with n=4–7 and wide CIs, only relatively large effects would be detectable.

**Limitations.** All results are descriptive and purely automatic; no external human judgments of purity or flow are included. n is small; CIs are wide; purity saturates near 1.0; the English-bleed detector is undocumented and may have false negatives; figures are referenced but not regenerated in this revision; we make no claims about internal training methods.

## 7. Reproducibility Statement

All numbers in this paper are taken verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. Models: `naiss-se/hemma-gemma-4-12b-v0.8-flow` and `naiss-se/hemma-gemma-4-12b-v0.7`; embedding model `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX. Decoding temperatures: 0.1, 0.4, 0.7, 0.9. The summaries do not report max tokens, sampling seeds, prompt text, or decoding configuration beyond temperature. Figures are referenced as `figures/fig1_main_results.png` and `figures/fig2_ablation.png`; they are not regenerated here and are not independently verified against the JSON values in this revision. No internal model details are assumed or reported.