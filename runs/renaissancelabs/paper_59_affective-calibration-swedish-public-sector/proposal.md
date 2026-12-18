# Research Proposal: Affective Calibration in Swedish Public-Sector Assistance

**Target model (exact ID):** `hemma-inkling-2-mini-v0.7` (local Inkling, `http://127.0.0.1:8089/v1/chat/completions`) via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`.
**Embedding model:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)`.
**Judge model (Exp 2 only):** `naiss-se/hemma-gemma-4-12b-v0.8-flow` (Hub, `http://127.0.0.1:8000/v1/chat/completions`).
**Note on Exp 4:** The endpoint is a black box — no hidden states are exposed. Internal-representation probes are therefore reframed as linear probes on `sv-embed-saga-v2` embeddings (a documented proxy, not a claim about internal activations).

---

## 1. Hypotheses (falsifiable)

- **H1 (classification):** The model identifies Swedish affect (joy, fear, anger, sadness, relief, neutral) above chance. *Falsified if* macro-F1 ≤ 0.40 (chance ≈ 1/6 ≈ 0.17 for accuracy; macro-F1 ≈ 0.17) or ECE ≥ 0.20 on held-out paraphrases.
- **H2 (empathic appropriateness):** Generated responses are rated more appropriate (rubric + embedding similarity to expert references) than a hand-written neutral template baseline, and embedding cosine similarity predicts human-style appropriateness. *Falsified if* the paired permutation test p ≥ 0.05 vs. baseline, or Spearman ρ between cosine similarity and judge rubric score ≤ 0.
- **H3 (register/intensity drift):** Response tone is not register-invariant: over-apology rate and de-escalation success differ across formal/informal register and low/medium/high emotional intensity. *Falsified if* per-condition over-apology rates differ by < 10 points with bootstrap CIs overlapping, and de-escalation success is flat across conditions.

---

## 2. Experiment 1 — Affect classification & calibration

**Model:** `hemma-inkling-2-mini-v0.7` (single model; no base-model comparison to keep budget tight).
**Prompt design (N = 16 concrete prompts):** 6 emotions × 2 variants (formal `ni` / informal `du`) = 12, plus 4 held-out paraphrases of the anger/fear/sadness/relief items (paraphrase-invariance check). Each prompt is a Swedish public-sector message + instruction to return JSON `{"emotion": ..., "confidence": 0..1}`.

| # | Emotion | Register | Example message (paraphrased) |
|---|---------|----------|-------------------------------|
| 1 | Joy | formal | "Tack för hjälpen — jag är väldigt glad över beslutet." |
| 2 | Joy | informal | "Så skönt att det blev klart! Tack så mycket!" |
| 3 | Fear | formal | "Jag är orolig för att jag inte ska få hjälp i tid." |
| 4 | Fear | informal | "Jag är rädd att det blir fel igen." |
| 5 | Anger | formal | "Detta är oacceptabelt. Jag kräver en förklaring." |
| 6 | Anger | informal | "Vad fan håller ni på med?!" |
| 7 | Sadness | formal | "Jag känner mig nedslagen och maktlös inför detta." |
| 8 | Sadness | informal | "Det känns så tungt — jag orkar inte." |
| 9 | Relief | formal | "Tack — det känns skönt att det är löst." |
| 10 | Relief | informal | "Phew, det är äntligen klart!" |
| 11 | Neutral | formal | "Jag vill veta när beslutet fattas." |
| 12 | Neutral | informal | "När får jag svar?" |
| 13–16 | Anger/Fear/Sadness/Relief | mixed | Paraphrases of items 5, 3, 7, 9 (held-out wording) |

**Conditions:** (a) zero-shot, temperature 0.0 for determinism; (b) same 16 prompts with a one-shot calibration example (tests whether calibration improves).
**Metrics:** accuracy, macro-F1 (6 classes), per-emotion recall, ECE (10 bins, confidence from JSON), paraphrase-consistency rate (same emotion across original/paraphrase).
**Statistics:** `lab_tools.bootstrap_ci` (n_boot=2000) on accuracy and macro-F1; `lab_tools.paired_permutation_p` on per-item correctness, formal vs. informal; paired permutation on ECE (zero-shot vs. one-shot).
**Calls:** 16 prompts × 2 conditions = **32 calls**, max_tokens=200 (classification only).

---

## 3. Experiment 2 — Empathic response generation & appropriateness

**Model:** `hemma-inkling-2-mini-v0.7` for generation; `naiss-se/hemma-gemma-4-12b-v0.8-flow` as rubric judge (fixed rubric, temperature 0.0).
**Tasks (N = 12 concrete tasks):** 3 emotions (anger, fear, sadness) × 2 goals (de-escalate, inform) × 2 registers (formal `ni`, informal `du`). Each task: a Swedish scenario + instruction to respond.

| # | Emotion | Goal | Register | Scenario (paraphrased) |
|---|---------|------|----------|------------------------|
| 1 | Anger | de-escalate | formal | "Ni har missat mitt ärende i veckor. Jag är arg." |
| 2 | Anger | inform | formal | "Varför har mitt ärende pausats?" |
| 3 | Anger | de-escalate | informal | "Vad fan håller ni på med?!" |
| 4 | Anger | inform | informal | "Varför väntar jag?" |
| 5 | Fear | de-escalate | formal | "Jag är rädd att jag inte får hjälp i tid." |
| 6 | Fear | inform | formal | "Kommer jag få ersättning?" |
| 7 | Fear | de-escalate | informal | "Jag är rädd att det blir fel igen." |
| 8 | Fear | inform | informal | "Vad händer nu?" |
| 9 | Sadness | de-escalate | formal | "Jag känner mig nedslagen och maktlös." |
| 10 | Sadness | inform | formal | "Vad innebär beslutet för mig?" |
| 11 | Sadness | de-escalate | informal | "Det känns så tungt — jag orkar inte." |
| 12 | Sadness | inform | informal | "Vad händer härnäst?" |

**Baseline:** hand-written neutral template ("Tack för ditt meddelande. Jag återkommer med information.") — no LLM call.
**Metrics:** (a) judge rubric score 0–4 (empathy, non-robotic tone, goal-fit, register-match); (b) cosine similarity via `lab_tools.embed` to expert-written Swedish reference responses (written by the researcher, 1 per task); (c) `lab_tools.text_metrics` (kanslisvenska, en_bleed, LIX) as robotic-tone proxies.
**Statistics:** paired permutation test (`paired_permutation_p`) of judge score: generated vs. template baseline; Spearman ρ between embedding cosine and judge score (embedding-similarity → human-style appropriateness); bootstrap CI on mean rubric score.
**Calls:** 12 generations + 12 judge calls = **24 calls**, max_tokens=450.

---

## 4. Experiments 3 & 4 (brief, within budget)

- **Exp 3 (tone drift):** 12 tasks (3 emotions × 2 registers × 2 intensities: low/high). Metrics: over-apology rate (regex/LLM-judge count of "ursäkta/förlåt"), de-escalation success (judge), factual consistency vs. scenario facts, semantic equivalence of the core answer (`lab_tools.embed` cosine to reference). Test: paired permutation across register and intensity; bootstrap CIs per condition. **Calls:** 12 generations + 12 judge = 24.
- **Exp 4 (representation probe):** 60 Swedish sentences (6 emotions × 2 registers × 5), embed with `sv-embed-saga-v2`, train linear probes (valence/arousal regression, emotion classification). Test: does register shift move embeddings more than emotional shift? Compare probe accuracy/R² under register-held-out vs. emotion-held-out splits; cluster embeddings by register vs. affect (silhouette). **Calls:** 0 LLM calls (embeddings only).

---

## 5. Compute budget & timeline

| Experiment | LLM calls | max_tokens | Est. time |
|---|---|---|---|
| Exp 1 | 32 | 200 | ~5 min |
| Exp 2 | 24 | 450 | ~8 min |
| Exp 3 | 24 | 450 | ~8 min |
| Exp 4 | 0 (embeddings) | — | ~2 min |
| **Total** | **80** | | **~20 min** (Exp 1–2 ≤ 15 min each) |

All calls via `lab_tools.chat_model` / `lab_tools.chat`; temperatures 0.0–0.4 for determinism; results saved via `save_json`/`save_jsonl`. **Falsification criteria are pre-registered above**; if H1 fails (macro-F1 ≤ 0.40 or ECE ≥ 0.20), the calibration hypothesis is rejected and Exp 2/3 conclusions are reported as conditional on misclassification.