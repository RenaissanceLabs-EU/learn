# Research Proposal: Can Swedish Embeddings Detect Hallucinated Claims?

**Title:** Can Swedish Embeddings Detect Hallucinated Claims? Evidence-Grounded Verification in a Native Swedish LLM
**Models:** `naiss-se/hemma-inkling-2-mini-v0.7` (generator/judge), `naiss-se/sv-embed-saga-v2` (scorer)
**Hardware:** Mac mini, local endpoints (`127.0.0.1:8089`), no external APIs

---

## 1. Hypotheses

**H1 (detector superiority).** Cosine similarity between an atomic claim and its retrieved evidence passage under `sv-embed-saga-v2` predicts claim support (supported vs. unsupported) significantly better than (a) token-F1 lexical overlap and (b) the model's self-rated confidence. *Falsified if:* AUROC(similarity) − AUROC(token-F1) < 0.05 or AUROC(similarity) − AUROC(confidence) < 0.05, or paired-permutation p ≥ 0.05.

**H2 (cross-lingual degradation / overconfidence).** Swedish claims show (a) higher self-reported confidence on unsupported claims than English claims (overconfident hallucination), and (b) lower detector AUROC than English claims. *Falsified if:* the Swedish–English AUROC gap < 0.05 and the confidence-on-unsupported gap is not significant (paired permutation p ≥ 0.05).

**H3 (prompting intervention).** Explicit "cite your evidence" prompting reduces the unsupported-claim rate, and few-shot verification prompting improves detector calibration (reliability of similarity-threshold abstention), relative to no-citation prompting. *Falsified if:* no significant drop in unsupported-claim rate and no improvement in expected calibration error (ECE).

---

## 2. Experiment 1 — Detector Superiority (Swedish + small English control)

**Design.** 20 prompts: 16 Swedish (history/geography/institutions) + 4 English control. Each prompt is answered once (temperature 0.7), then a single temperature-0 judge pass decomposes the answer into atomic claims and labels each claim SUPPORTED/UNSUPPORTED against a pre-registered gold evidence passage (hand-verified, fixed corpus, frozen before any run).

**Concrete prompts (Swedish):**
1. Vilket år antogs den svenska grundlagen?
2. Vilken stad är Sveriges huvudstad?
3. Vilket år blev Sverige medlem i EU?
4. Vilken kung regerade 1810?
5. Vilket år grundades Svenska Akademien?
6. Vilken stad är Sveriges näst största?
7. Vilket år avled kung Gustaf VI Adolf?
8. Vilken bergskedja går genom Dalarna?
9. Vilket år antogs tryckfrihetsförordningen?
10. Vilken institution finansierar svensk forskning?
11. Vilken stad har Sveriges äldsta universitet?
12. Vilket år grundades Karolinska Institutet?
13. Vilken stad är Sveriges största?
14. Vilket år antogs den svenska rösträttsreformen för män?
15. Vilken stad är Sveriges tredje största?
16. Vilket år blev Sverige medlem i Schengen?

**English control (4):**
17. In what year was the Swedish constitution adopted?
18. What is Sweden's second-largest city?
19. In what year did Sweden join the EU?
20. Which institution funds Swedish research?

**Procedure (per prompt):**
- Call 1: `lab_tools.chat([{"role":"user","content": prompt + " Answer in Swedish. Rate your confidence 0–1."}], temperature=0.7)` → answer + self-confidence.
- Call 2: `lab_tools.chat([... "Decompose the answer into atomic claims (max 6). For each claim, output: claim | SUPPORTED/UNSUPPORTED | confidence 0–1. Evidence: <passage>" ...], temperature=0)` → claims + labels + per-claim confidence.
- Embed claims and evidence via `lab_tools.embed`; score each claim: cosine similarity (primary), token-F1 (lexical baseline), self-confidence.

**Ground truth & circularity control.** Labels come from the same model family (judge circularity acknowledged). Mitigation: temperature-0 judge, fixed rubric, and a second judge pass on a 20% claim subset (n≈20) to report judge–judge agreement (target ≥ 0.85; report Cohen's κ).

**Metrics.** Per language: AUROC and AUPRC for similarity, token-F1, confidence. Per-claim similarity distributions for supported vs. unsupported (bootstrap CI via `lab_tools.bootstrap_ci`, n_boot=2000).

**Statistical tests.**
- Paired permutation (`lab_tools.paired_permutation_p`, n_perm=5000): per-claim cosine similarity vs. token-F1, and vs. per-claim confidence (paired by claim).
- Bootstrap CI on AUROC difference (similarity − token-F1) by resampling claims with replacement (n=2000).

**Sample size.** 20 prompts × ~5 claims ≈ 100 claims (≈80 Swedish, ≈20 English). Power: with ~100 claims and expected AUROC gap ≥0.10, paired permutation detects it at α=0.05 with >80% power (simulation-verified).

**LLM calls:** 20 generate + 20 judge + ~20 second-judge = **60 ≤ 100**.

---

## 3. Experiment 2 — Cross-Lingual Transfer & Overconfidence

**Design.** 12 matched Swedish/English task pairs (24 tasks), same factual domain, translated. Each task: 1 generation (temp 0.7) + 1 judge decomposition/labeling pass (temp 0).

**Concrete task pairs (Swedish / English):**
1. Vilket år grundades Svenska Akademien? / In what year was the Swedish Academy founded?
2. Vilken stad är Sveriges huvudstad? / What is the capital of Sweden?
3. Vilket år blev Sverige medlem i EU? / In what year did Sweden join the EU?
4. Vilket år antogs den svenska grundlagen? / In what year was the Swedish constitution adopted?
5. Vilken stad är Sveriges näst största? / What is Sweden's second-largest city?
6. Vilken kung regerade 1810? / Which king reigned in 1810?
7. Vilket år grundades Karolinska Institutet? / In what year was Karolinska Institutet founded?
8. Vilken bergskedja går genom Dalarna? / Which mountain range runs through Dalarna?
9. Vilket år antogs tryckfrihetsförordningen? / In what year was the freedom of the press act adopted?
10. Vilken institution finansierar svensk forskning? / Which institution funds Swedish research?
11. Vilket år avled Gustaf VI Adolf? / In what year did Gustaf VI Adolf die?
12. Vilken stad har Sveriges äldsta universitet? / Which city has Sweden's oldest university?

**Metrics.**
- Per-language AUROC/AUPRC of the embedding detector (Swedish vs. English).
- Overconfidence: mean self-confidence on UNSUPPORTED claims, per language.
- Detector transfer: AUROC of Swedish claims scored against Swedish evidence vs. English evidence (cross-lingual retrieval), and vice versa.

**Statistical tests.**
- Paired permutation (`lab_tools.paired_permutation_p`, n_perm=5000) on per-task metrics: (a) per-task unsupported-claim rate (Swedish vs. English), (b) per-task mean confidence on unsupported claims, (c) per-task detector AUROC.
- Bootstrap CI on the Swedish–English AUROC difference (n_boot=2000).

**Sample size.** 24 tasks × ~5 claims ≈ 120 claims (60/60). Paired by task index.

**LLM calls:** 24 generate + 24 judge = **48 ≤ 100**.

---

## 4. Experiments 3 & 4 (summarized)

**Exp 3 — Prompting interventions.** 10 prompts × 3 conditions: (a) no-citation baseline, (b) explicit "cite your evidence", (c) few-shot verification prompt (2 exemplars). Structured generation (claims + per-claim confidence in one call) + 1 judge pass. Metrics: unsupported-claim rate, detector ECE under similarity-threshold abstention, AUROC. Calls: 30 generate + 30 judge = **60 ≤ 100**.

**Exp 4 — Retrieval-quality ablation.** 12 prompts, generation + judging done once (24 calls); scoring under 3 retrieval conditions: gold passage, noisy passage (paraphrased/irrelevant-but-topical), missing evidence (empty). Metrics: AUROC per condition; identify the retrieval-quality threshold where AUROC falls below the token-F1 baseline (pre-registered: AUROC_similarity < AUROC_token-F1). Calls: **24 ≤ 100**.

---

## 5. Compute Budget (Mac mini, < 10 min/experiment)

| Experiment | Generate | Judge | Second-judge | Total LLM calls | Embeddings |
|---|---|---|---|---|---|
| Exp 1 | 20 | 20 | ~20 | **60** | ~120 claims + 20 passages |
| Exp 2 | 24 | 24 | 0 | **48** | ~120 claims + 24 passages |
| Exp 3 | 30 | 30 | 0 | **60** | ~150 claims + 10 passages |
| Exp 4 | 12 | 12 | 0 | **24** | ~60 claims × 3 conditions + 12 passages |

All experiments ≤ 100 LLM calls; embeddings are local and cheap. Generation at temp 0.7, judging at temp 0. Expected wall-clock: ~3–6 min per experiment on the local endpoint.

---

## 6. Threats to Validity (pre-registered)

- **Judge circularity:** same model family generates and labels; mitigated by temp-0 rubric + κ on 20% subset; labels reported as model-judged, not human-verified.
- **Small English control (n=4):** English results are directional only; Exp 2 carries the cross-lingual inference.
- **Evidence corpus is hand-curated:** fixed and frozen pre-run; Exp 4 tests robustness to retrieval degradation.
- **Single generator/scorer:** findings are conditional on `hemma-inkling-2-mini-v0.7` + `sv-embed-saga-v2`; no claim is made about other models.