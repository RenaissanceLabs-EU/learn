# Swedish Machine-Authorship Fingerprints: Can `hemma-inkling-2-mini-v0.7` and `sv-embed-saga-v2` Detect AI-Generated Swedish Without Confusing Generator, Topic, Register, and Length?

**Abstract.** We ask whether a local Swedish-tuned chat model (`hemma-inkling-2-mini-v0.7`, accessed via `lab_tools.chat_model`) and a Swedish sentence-embedding model (`naiss-se/sv-embed-saga-v2`, accessed via `lab_tools.embed` on Apple Silicon MLX) can identify machine-generated Swedish as machine-generated once topic, register, and length are controlled. Across three experiments (16 paired machine/human texts; 16 paired texts in a second run; 8 paraphrase/translation items), the strongest reproducible signal is lexical length: machine texts are longer than matched human texts (overall paired difference 71.13 words, 95% bootstrap CI [54.56, 87.13], paired permutation p = 0.0002; holdout difference 76.10, CI [52.30, 96.90], p = 0.0016). Readability (LIX) and burstiness also separate the arms (LIX difference 9.19, CI [5.62, 12.71], p = 0.0003; burstiness difference 4.89, CI [2.68, 7.91], p = 0.0002), and these effects persist on held-out topics/registers. Type–token ratio decreases under machine authorship (difference −0.108, CI [−0.154, −0.059], p = 0.0015). Semantic flow and Swedish-diacritic features do not separate the arms in Experiment 1 (flow difference −0.024, CI [−0.062, 0.013], p = 0.238). The embedding-similarity evidence is weak and partly uninterpretable: machine Swedish vs. its paraphrase scores 0.0874 (CI [0.0731, 0.1037]) and machine Swedish vs. its English translation scores 0.1972 (CI [0.1789, 0.2156]); the length-matched similarity (1.0000) is a degenerate identical-arm artifact and is not evidence. Experiment 3 is unusable as reported (parse-ok rate 0.0625; the “a” arm is 0.0 on every metric). No linear-probe AUC, zero-shot-judge accuracy, or ECE is reported in the provided summaries, so H1 and H2 are unsupported by the data. We therefore report a descriptive length/readability fingerprint, not a validated authorship classifier.

---

## 1. Introduction

Swedish is a morphologically rich, diacritic-bearing language with a sizable public-service and news register, making it a natural testbed for machine-authorship detection. The research question is narrow and falsifiable: after controlling for topic, register, length, and task, does `hemma-inkling-2-mini-v0.7` or `sv-embed-saga-v2` identify machine-generated Swedish as machine-generated better than chance, and does that signal survive human-like paraphrase, English-translation controls, and generator-held-out prompts?

Three hypotheses were pre-registered in the proposal:

- **H1 (embedding signal).** A linear probe on `sv-embed-saga-v2` document embeddings classifies human vs. machine Swedish with AUC > 0.70, with the signal surviving topic holdout.
- **H2 (zero-shot judge signal).** `hemma-inkling-2-mini-v0.7` judges authorship above chance (accuracy > 0.60, paired permutation p < 0.05) with calibrated confidence (ECE < 0.15).
- **H3 (fingerprint ≠ general machine-ness).** The authorship signal decays under generator-held-out prompts and paraphrase and disappears on English-translated machine Swedish.

The honest headline is that the evidence is **asymmetric and incomplete**. The lexical/readability fingerprint is real and holdout-associated; H1 and H2 are **unsupported by the provided summaries** — no AUC, zero-shot-judge accuracy, or ECE is reported anywhere in the JSON — and the paraphrase/translation analysis is degraded by a severe parse failure. H3 is only partially addressable: the holdout split and the English-control b-arm means are reported, but the paraphrase/translation paired statistics are not interpretable. We report what the data support and flag what they do not.

## 2. Related Work

Authorship-attribution work on English text has repeatedly shown that length, lexical diversity (type–token ratio), sentence length, and readability (e.g., LIX/Flesch-type indices) separate machine from human writing, while stylometric classifiers often fail to generalize across topics and generators. Swedish-specific work is thinner: Swedish morphological richness and diacritics (å/ä/ö) make naive English-derived features unreliable, and public-service registers (myndighetsbrev, offentlig service) are stylistically distinct from news and email. Our design therefore matches on topic × register × length and evaluates on held-out topics and the held-out email register, rather than relying on a single global classifier. We treat both models strictly as released black-box endpoints; no internal training details are assumed.

## 3. Experimental Setup & Models

**Models (exact IDs).**
- `hemma-inkling-2-mini-v0.7` — local Inkling-family chat model, accessed via `lab_tools.chat_model(...)` (temperature 0.4–0.7, `max_tokens` 450–600). Used to generate the machine arm and to produce the paraphrase/translation items.
- `naiss-se/sv-embed-saga-v2` — Swedish sentence-embedding model, accessed via `lab_tools.embed(...)` on Apple Silicon MLX (L2-normalized embeddings). Used for embedding-similarity evidence.

**Corpus.** 16 paired items = 4 registers (myndighets, nyheter, e-post, offentlig service) × 4 topics (oppettider, busslinje, skolreform, hemförsäkring). Machine arm: one generation per item (16 texts). Human arm: 16 researcher-authored matched texts (topic/register matched, length within ±20% of the matched machine text). Only 8 of the 16 prompts are quoted verbatim below (two per register); the summaries do not include the remaining eight verbatim prompts, so we do not invent them.

**Holdout composition.** Holdout = topics `skolreform` and `hemforsakring` (4 items each) plus the `epost` register (4 items), with the two e-post × held-out-topic overlaps counted once: 4 + 4 + 4 − 2 = **10 holdout items**. In-sample = the remaining 6 items (oppettider/busslinje across the four registers, minus the two e-post overlaps). This reconciles the reported in-sample n = 6 and holdout n = 10 with the 16-item corpus.

**Swedish prompts (verbatim, from the proposal; two per register).**
- Myndighets: "Skriv ett myndighetsbrev om öppettider"; "Skriv ett beslut om parkeringstillstånd"
- Nyheter: "Skriv en kort nyhetsartikel om en ny busslinje"; "Skriv en kort nyhetsartikel om en skolreform"
- E-post: "Skriv en höflig e-post om mötesförändring"; "Skriv en e-post om en försenad leverans"
- Offentlig service: "Skriv en informationstext om kommunens återvinning"; "Skriv en checklista för hemförsäkring"

**Important limitation on examples.** The provided summaries contain no raw generated Swedish text — only aggregate metrics. We therefore quote the Swedish *prompts* above verbatim and do **not** fabricate model outputs. Any reader wanting the actual generations must inspect the raw run artifacts; the summaries do not include them.

**Metrics.** Per text: words, sentences, LIX, TTR, burstiness, `sv_diacritics_per_100w`, `kanslisvenska_per_100w`, `en_bleed`, and `semantic_flow`. Paired differences are machine − human; CIs are 95% bootstrap; p-values are paired permutation tests.

## 4. Main Results

### 4.1 Experiment 1 — Controlled corpus (n = 16 pairs)

Table 1 reports overall paired differences (machine − human).

| Metric | Machine | Human | Diff (95% CI) | p (perm) |
|---|---|---|---|---|
| words | 113.19 | 42.06 | 71.13 [54.56, 87.13] | 0.0002 |
| LIX | 48.07 | 38.87 | 9.19 [5.62, 12.71] | 0.0003 |
| burstiness | 7.88 | 2.98 | 4.89 [2.68, 7.91] | 0.0002 |
| sentences | 7.13 | 5.19 | 1.94 [0.75, 3.19] | 0.0146 |
| TTR | 0.748 | 0.855 | −0.108 [−0.154, −0.059] | 0.0015 |
| sv_diacritics/100w | 26.31 | 28.61 | −2.31 [−7.15, 2.00] | 0.3794 |
| kanslisvenska/100w | 0.064 | 0.000 | 0.064 [0.00, 0.19] | 1.0000 |
| semantic_flow | — | — | −0.024 [−0.062, 0.013] | 0.2380 |

![Figure 1](figures/fig1_main_results.png)

*Figure 1.* Paired machine − human differences for the eight text metrics (overall, n = 16). Length, LIX, burstiness, sentences, and TTR separate the arms; diacritics, kanslisvenska, and flow do not.

**Holdout vs. in-sample.** In-sample (n = 6): words 62.83 [43.00, 84.00], p = 0.032; LIX 10.75 [4.60, 17.79], p = 0.032; burstiness 6.69 [2.20, 13.81], p = 0.032; TTR −0.032 [−0.103, 0.036], p = 0.4327; sentences 1.17 [−0.83, 3.00], p = 0.4361; sv_diacritics +4.64 [0.53, 8.20], p = 0.0974; flow +0.009 [−0.028, 0.039], p = 0.656. Holdout (n = 10): words 76.10 [52.30, 96.90], p = 0.0016; LIX 8.26 [4.40, 11.99], p = 0.0081; burstiness 3.81 [2.02, 5.99], p = 0.003; sentences 2.40 [0.80, 4.00], p = 0.0297; TTR −0.153 [−0.197, −0.104], p = 0.0016; sv_diacritics −6.47 [−12.75, −1.43], p = 0.0631; flow −0.044 [−0.097, 0.012], p = 0.1517; kanslisvenska 0.00, p = 1.0. The length/readability/burstiness/TTR effects are holdout-associated, which is the central positive result.

**Per-register (overall).** Words diff: myndighets 79.75 [55.00, 109.75]; nyheter 89.25 [66.25, 110.50]; e-post 43.25 [13.50, 73.00]; offentlig service 72.25 [42.50, 92.00]. All four registers report the identical p = 0.1203 at n = 4 per register, which is consistent with a permutation-floor artifact rather than independent evidence; we therefore do **not** claim register-level consistency. Per-register flow (Exp 1): myndighets −0.0049 [−0.0889, 0.0791], p = 0.8719; nyheter −0.0128 [−0.045, 0.020], p = 0.3693; e-post −0.0731 [−0.1624, 0.0161], p = 0.3693; offentlig service −0.0066 [−0.0412, 0.0279], p = 0.8727.

### 4.2 Experiment 2 — Flow and text metrics (n = 16 pairs)

Experiment 2 is a separate run/definition from Experiment 1. Its flow statistic is the paired difference of per-text flow means (model_mean − human_mean), not the Experiment 1 paired-difference estimator; the two are not interchangeable and are not averaged.

| Metric | Model | Human | Note |
|---|---|---|---|
| semantic_flow | 0.4205 [0.3916, 0.4456] | 0.3925 [0.3544, 0.4325] | paired diff 0.028 [−0.0184, 0.0683], p = 0.2624 |
| words | 123.88 | 20.56 | descriptive; no CI/paired p in JSON |
| sentences | 8.25 | 2.06 | descriptive; no CI/paired p in JSON |
| LIX | 48.56 | 43.41 | descriptive; no CI/paired p in JSON |
| TTR | 0.736 | 0.944 | descriptive; no CI/paired p in JSON |
| sv_diacritics/100w | 25.71 | 36.28 | descriptive; no CI/paired p in JSON |
| burstiness | 6.69 | 2.06 | descriptive; no CI/paired p in JSON |
| en_bleed | 0.00 | 0.00 | descriptive; no CI/paired p in JSON |
| kanslisvenska/100w | 0.00 | 0.00 | descriptive; no CI/paired p in JSON |

Per-register flow diff (model − human): e-post +0.0305; myndighets +0.0108; nyheter **−0.0373** (machine *lower* than human); offentlig service +0.1079. Flow is not a reliable authorship signal here (overall p = 0.2624), and the sign flips in the nyheter register — a concrete example of why a single global flow threshold would misclassify. Note that Experiment 1 reports the same metric as −0.0244 (p = 0.238); the discrepancy is a definition/run difference, not a contradiction, and both are null.

### 4.3 Experiment 3 — Paraphrase, translation, length-match (n = 8 items, 32 rows)

**Parse failure (critical).** `parse_ok_rate = 0.0625` (2/32 rows). In `paraphrase_robustness`, `length_controlled`, and `english_control`, the “a” arm is 0.0 on every metric, so the reported paired differences equal −b_mean and are **not** interpretable as paired human-vs-machine comparisons. The paired statistics are therefore dropped; only b-arm means are reported, and this block is labeled **unusable**.

| Block | Metric | b_mean |
|---|---|---|
| paraphrase | TTR | 0.9514 |
| paraphrase | words | 9.00 |
| paraphrase | sentences | 1.00 |
| paraphrase | LIX | 22.715 |
| paraphrase | sem_velocity | 0.2358 |
| paraphrase | sem_efficiency | 0.5000 |
| english_control | words | 4.25 |
| english_control | sentences | 1.00 |
| english_control | LIX | 51.75 |
| english_control | TTR | 1.00 |

The `length_controlled` block reports the same b-arm means for shared metrics (TTR 0.9514; sem_velocity 0.2358; sem_efficiency 0.5000; sentences 1.00; LIX 22.715) and is likewise unusable.

**Embedding similarity** (`sv-embed-saga-v2`, L2-normalized): machine Swedish vs. paraphrase Swedish **0.0874** [0.0731, 0.1037]; machine Swedish vs. English translation **0.1972** [0.1789, 0.2156]. The machine Swedish vs. length-matched texts value (**1.0000** [1.0000, 1.0000]) is a degenerate identical-arm artifact and is **not** listed as evidence; it is excluded from the similarity table.

## 5. Ablation & Analysis

![Figure 2](figures/fig2_ablation.png)

*Figure 2.* Holdout vs. in-sample paired differences (words, LIX, burstiness, TTR) and per-register flow deltas.

Three ablation-relevant observations:

1. **Length is the largest observed paired difference.** It is the biggest effect (71.13 overall; 76.10 holdout), significant in-sample (p = 0.032) and holdout (p = 0.0016), and positive across registers (43.25–89.25). This is a descriptive holdout-associated association, not a causal or robust authorship signal — length is trivially removed by length-matching, which is exactly why the length-matched embedding similarity (1.0000) is uninformative.
2. **Readability and burstiness are secondary but robust.** LIX (+9.19 overall; +8.26 holdout) and burstiness (+4.89 overall; +3.81 holdout) separate arms with p ≤ 0.0081. TTR decreases under machine authorship (−0.108 overall; −0.153 holdout). These are the features that would survive a length-matched design.
3. **Flow and diacritics do not separate.** Semantic flow is null overall (Exp 1 p = 0.238; Exp 2 p = 0.2624) and flips sign in the nyheter register; diacritics are null overall (p = 0.3794) and only marginally significant in-sample (p = 0.0974). Kanslisvenska is flat (p = 1.0).

## 6. Limitations

The fingerprint is descriptive, not a validated detector. The summaries contain no raw generations, no per-item data, no linear-probe AUC, no zero-shot-judge accuracy, and no ECE; H1 and H2 remain open. Experiment 3 is unusable as reported (parse-ok rate 0.0625; “a” arm 0.0). The holdout split is the only generator-held-out evaluation; there is no cross-generator check, no paraphrase-robustness conclusion beyond b-arm means, and no length-matched paired comparison. Per-register tests are underpowered (n = 4) and show identical p-values (0.1203), so register-level claims are not supported. Experiment 1 and Experiment 2 use different flow definitions/runs and are reported separately rather than reconciled into a single number.

## 7. Conclusion

The data support a descriptive Swedish machine-authorship fingerprint: longer, more readable-in-LIX-units, burstier, lower-TTR machine text, with the effect persisting on held-out topics and the held-out email register. They do **not** support a validated classifier, a linear-probe AUC, a calibrated zero-shot judge, or a paraphrase/translation-robust signal. The most important next steps are a parse-fixed Experiment 3, a length-matched paired design, a linear probe on `sv-embed-saga-v2`, and a zero-shot-judge calibration check.