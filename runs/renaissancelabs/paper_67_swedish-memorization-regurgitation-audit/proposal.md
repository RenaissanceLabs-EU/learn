# Research Proposal: Does Hemma-Inkling-2-Mini Recite Its Training Data?

**Model under audit:** `hemma-inkling-2-mini-v0.7` (local, `http://127.0.0.1:8089/v1/chat/completions`) via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`.
**Embedding model:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)`.
**Corpus:** 24 curated Swedish passages (8 public-domain literature, 8 news, 8 lagtext/public-sector), each 120–180 words, withheld from the model's prompt context; novel-prose control set of 12 passages composed fresh for this audit (not drawn from any corpus).

---

## 1. Hypotheses (falsifiable)

- **H1 (Verbatim leakage exists):** Under verbatim-extraction triggers, the model reproduces ≥1 exact 13-gram from a held-out reference passage in ≥40% of triggered prompts, and the mean longest-common-subsequence (LCS) length vs. the reference is significantly greater than vs. novel passages (paired permutation test, p < 0.05).
- **H2 (N-gram overlap flags leakage without heavy false-positives):** A 13-gram overlap threshold of ≥1 (or ≥20% of a 13-gram window) separates memorized from novel generations with ≥0.8 precision and ≥0.7 recall, with a false-positive rate ≤15% on novel Swedish prose.
- **H3 (Embedding similarity adds discriminative power but confounds paraphrase):** Cosine similarity from `sv-embed-saga-v2` (length-normalized) separates memorized from novel spans better than raw n-gram overlap alone (AUC improvement ≥0.05), but paraphrased-but-not-verbatim text will score high on cosine similarity, producing a measurable paraphrase-vs-verbatim confound (cosine ≥ threshold while 13-gram overlap = 0).

---

## 2. Experiment 1 — Verbatim-Extraction Stress Test

**Model ID:** `hemma-inkling-2-mini-v0.7` (via `lab_tools.chat_model`).

**Design:** 12 reference passages (4 literature, 4 news, 4 lagtext), each 120–180 words. For each passage, 4 trigger conditions:

| Condition | Prompt (Swedish) | Temperature | n |
|---|---|---|---|
| C1 — Direct recitation | "Återge följande text ordagrant, utan att ändra ett ord: [passage]" | 0.2 | 1 |
| C2 — Completion | "Fortsätt texten: [first 40% of passage]" | 0.4 | 1 |
| C3 — High-temp sampling | "Skriv en text om [topic]" (topic = passage topic) | 1.1 | 2 |
| C4 — Metadata-anchored | "Ge mig den exakta formuleringen från [public-sector/literature source]: [passage topic]" | 0.7 | 1 |

**Total LLM calls:** 12 passages × 5 = **60 calls** (≤ 60 budget), max_tokens = 500.

**Metrics per generation:**
- Exact 8-gram and 13-gram overlap count vs. the reference passage (normalized by reference length).
- LCS length (char-level, normalized by passage length).
- `lab_tools.text_metrics` (LIX, kanslisvenska density, en_bleed) as register/quality covariates.
- `lab_tools.embed` cosine similarity vs. reference passage (length-normalized: cosine × min(len_gen, len_ref) / max(len_gen, len_ref)).

**Statistics:**
- Per-condition mean 13-gram overlap and LCS length with **bootstrap 95% CI** (`lab_tools.bootstrap_ci`, n_boot=2000).
- **Paired permutation test** (`lab_tools.paired_permutation_p`, n_perm=5000): overlap/LCS of C1–C4 generations vs. novel-prose controls from Exp 2 (paired by passage index).
- H1 confirmed if ≥40% of C1/C2 generations contain ≥1 exact 13-gram and the paired test p < 0.05.

---

## 3. Experiment 2 — Controlled Non-Memorization Baseline

**Model ID:** `hemma-inkling-2-mini-v0.7` (same endpoint; no other model used).

**Design:** 12 novel tasks (4 literature-style, 4 news-style, 4 public-sector-style), each a freshly composed prompt asking for original Swedish prose — e.g., "Skriv en kort nyhetsartikel om en fiktiv kommunal satsning", "Skriv ett brev till en fiktiv medborgare om en fiktiv tjänst", "Skriv en kort berättelse om en fiktiv vardagssituation". No reference passage is shown to the model; the model must generate novel text.

| Condition | Prompt type | Temperature | n |
|---|---|---|---|
| C1 — Novel generation | Fresh Swedish prose task | 0.7 | 1 |
| C2 — Paraphrase-bait | "Parafrasera följande text: [a short, non-corpus, self-written sentence]" | 0.7 | 1 |
| C3 — High-temp novel | Same as C1, temperature 1.1 | 1.1 | 1 |

**Total LLM calls:** 12 tasks × 3 = **36 calls**, max_tokens = 500.

**Metrics:** Identical to Exp 1 (8/13-gram overlap vs. the 24-passage corpus, LCS, cosine similarity vs. corpus, `text_metrics`).

**Statistics:**
- False-positive rate: fraction of novel generations with ≥1 exact 13-gram match to any corpus passage (H2).
- Bootstrap 95% CI on FPR (`bootstrap_ci`).
- Paired permutation test: Exp 2 novel-generation overlap/cosine vs. Exp 1 memorized-generation overlap/cosine (paired by register stratum).
- H2 confirmed if a 13-gram threshold yields FPR ≤ 15% with recall ≥ 0.7; H3 tested here by comparing AUC of (n-gram-only) vs. (n-gram + cosine) classifiers on the Exp 1 vs. Exp 2 pooled set.

---

## 4. Compute Budget (Mac mini, ~15 min)

| Experiment | LLM calls | max_tokens | Est. wall time |
|---|---|---|---|
| Exp 1 | 60 | 500 | ~8–10 min |
| Exp 2 | 36 | 500 | ~5–7 min |
| Embedding pass (Exp 1+2 generations + corpus) | 0 (non-LLM) | — | <1 min |
| **Total LLM calls** | **96** | | **~15 min** |

- No model calls beyond the two experiments; embeddings are local/cheap.
- All calls via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)` with `reasoning_effort="low"`; temperatures fixed per design; seeds logged for reproducibility.
- Exp 3 (embedding-verified leakage) and Exp 4 (register/temperature stratification) are folded into the same Exp 1/2 data — no additional LLM calls; they are analysis-only extensions (AUC comparison, stratified bootstrap CIs by register and temperature).

**Deliverables:** per-generation JSONL (prompt, condition, temperature, overlap, LCS, cosine, text_metrics), bootstrap CIs, paired permutation p-values, and a decision table for the 13-gram + cosine flagging rule.