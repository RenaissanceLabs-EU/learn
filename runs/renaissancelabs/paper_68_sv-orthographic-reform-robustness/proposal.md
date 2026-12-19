# Research Proposal: Orthographic Reform Robustness of Hemma-Inkling-2-Mini and sv-embed-saga-v2

**Models (exact IDs):** LLM = `hemma-inkling-2-mini-v0.7` (local, :8089) via `lab_tools.chat_model(...)`; Embeddings = `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)`. Temperature 0.4 for QA/classification, 0.7 for rewrites. All calls max_tokens ≤ 600.

## 1. Hypotheses (falsifiable)

- **H1 (LLM invariance):** Pre-reform vs post-reform spellings of identical Swedish content yield paired exact-match accuracy differences ≤ 0.10 (absolute) and calibration (ECE) difference ≤ 0.05. Reject if paired delta exceeds margin.
- **H2 (Embedding invariance):** Cosine similarity between reform-paired sentences exceeds unrelated-pair similarity by ≥ 0.15, and the reform-pair/unrelated-pair gap is significantly larger than zero (paired permutation p < 0.05). Reject if reform pairs cluster near unrelated pairs.
- **H3 (Cross-modal link):** Per-item embedding similarity (reform pair) is positively correlated with LLM correctness (Spearman ρ > 0.3); low-similarity reform pairs are disproportionately answered wrong/abstained.

## 2. Experiment 1 — Minimal-pair QA (LLM robustness)

**Design.** 16 controlled Swedish fact/comprehension items, each with a pre-reform and post-reform spelling of the same sentence (hv/v, th/t, ck/k, dt/tt, af/av, etc.), balanced across registers (everyday, legal/public-sector, news) and topics. Each item is prompted twice (pre-reform, post-reform), plus a "both-spellings" control. Prompt asks for a short exact answer and a confidence in [0,1].

**Conditions:** (a) pre-reform spelling, (b) post-reform spelling, (c) mixed-orthography control. N = 16 pairs × 2 conditions = 32 LLM calls (+ 16 control = 48 total).

**Metrics:** exact-match accuracy per condition; abstention rate; ECE; paired accuracy delta (post − pre) with bootstrap 95% CI (`bootstrap_ci`); paired permutation test (`paired_permutation_p`, n_perm=5000) on per-item correctness.

**Falsification:** H1 rejected if |paired accuracy delta| > 0.10 with CI excluding 0, or ECE delta > 0.05.

## 3. Experiment 2 — Embedding similarity structure

**Design.** Same 16 items: (a) reform-paired sentences (16 pairs), (b) matched unrelated pairs (16, same length/register, different content), (c) true paraphrases (16, post-reform, meaning-preserving rewordings). Embed all 48 sentences once (48 embed calls, batched via one `embed` call — no LLM cost).

**Metrics:** cosine similarity per pair type; reform-vs-unrelated gap with paired bootstrap CI; paired permutation test on the gap; Spearman correlation between per-item reform-pair similarity and Exp 1 per-item correctness (H3).

**Falsification:** H2 rejected if reform-pair mean similarity − unrelated-pair mean similarity < 0.15 or permutation p ≥ 0.05. H3 rejected if ρ ≤ 0.3.

## 4. Compute budget (Mac mini, ≤ 15 min)

| Exp | LLM calls | max_tokens | Embed calls | Est. time |
|---|---|---|---|---|
| Exp 1 | 48 | 450 | — | ~8–12 min |
| Exp 2 | 0 | — | 1 batched (48 texts) | < 1 min |
| Exp 3 (rewrite/summarize, optional) | 32 | 600 | 1 batched (64 texts) | ~10 min |
| Exp 4 (classification) | 32 | 450 | — | ~8 min |
| Exp 5 (mixed-effects, no new calls) | 0 | — | — | < 1 min |
| Exp 6 (human spot-check) | 0 | — | — | manual |

Exp 1+2 (core) ≈ 48 LLM calls, well under 60. Exp 3–4 are gated: run only if Exp 1–2 complete with ≥ 5 min margin. All experiments use temperature 0.4 (QA/classification) or 0.7 (rewrites), max_tokens 450–600.

## 5. Notes

- Pre-register margins (0.10 accuracy delta, 0.15 similarity gap, ρ > 0.3) and seeds before running.
- Human spot-check (Exp 6): 20 reform pairs + 10 rewrites rated by one expert for equivalence; report agreement with embedding similarity ranks.
- Known limitation: reform-pair construction is hand-curated; document all 16 pairs and keep a held-out set of 8 for confirmatory re-run.