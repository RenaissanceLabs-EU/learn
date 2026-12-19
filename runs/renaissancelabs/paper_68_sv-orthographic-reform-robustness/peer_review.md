**Peer Review & Provenance Audit**

1. **No numeric mismatches found.** Every figure in the draft (Exp 1: 0.750/0.8125/0.750 accuracy, ECE 0.250/0.3125/0.250, delta +0.0625, CI [0.000, 0.1875], p = 1.0, ECE delta +0.0625, h1_rejected = true; Exp 3: 0.9167/0.9167, velocity 0.0403→0.0429, delta +0.0026 CI [0.000, 0.0077], cosine 0.9379 [0.9163, 0.9592] vs. unrelated 0.385 [0.3682, 0.4029], p = 0.0005, LIX 20.2267→16.4575, kanslisvenska 0.000/0.000, 48 calls) matches the JSON exactly. The 0.5529 gap (0.9379 − 0.385) is arithmetically correct.

2. **Model IDs are consistent** (`hemma-inkling-2-mini-v0.7`, `naiss-se/sv-embed-saga-v2`), but the JSON contains no model field for the embedding model and no temperature/max_tokens/MLX-backend fields — the 0.4/0.7 temperatures, "Apple Silicon MLX," and `lab_tools` call paths are unverifiable from the artifacts. Flag as unverifiable, not wrong.

3. **H2 is supported by Exp 3, not by the pre-registered Exp 2.** H2 was pre-registered against the embedding-structure experiment (Exp 2), which returned `{}`. The draft correctly reports Exp 2 as missing, but then declares "H2 is supported" using Exp 3's reform-vs-unrelated cosine. That is a defensible reuse of the same quantity, but the paraphrase-pair structure and any Exp 2-specific claims remain untested — state explicitly that H2's support is Exp 3-derived.

4. **Unsupported causal/interpretive claims.** (a) "The model's behavior is driven by content rather than by which orthographic variant appears" — the mixed control is one condition; this is a suggestive comparison, not a causal demonstration. (b) "LIX drops ... consistent with the reform's general simplification of spelling" — LIX is a complexity metric of model outputs; the drop may reflect generation differences, not the reform. Rephrase as descriptive. (c) "Embedding similarity is the strongest signal in the study" — an unranked subjective claim; either drop it or justify it.

5. **Unverifiable/unsupported details.** "Held-out set of 8 pairs" (§6) appears nowhere in the JSON — remove or cite. "n_perm = 5000" and Exp 1's "48 LLM calls" (32 condition + 16 control) are not in the Exp 1 JSON (no n_llm_calls field); the arithmetic is internally consistent but unverifiable.

6. **Missing reporting.** Unrelated-pair n = 132 (JSON) is never stated in the text; Exp 3's degenerate CI [0.000, 0.000] is acknowledged but the near-zero-variance cause (identical accuracy across conditions) should be stated as the reason the CI is degenerate. No multiple-comparison correction across the three experiments is mentioned.

7. **Figures are placeholders.** `figures/fig1_main_results.png` and `fig2_ablation.png` are absent; the markdown image tags are retained. Do not publish with broken image