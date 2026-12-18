# Research Proposal: Irony in Swedish? A Controlled Probe of Sarcasm and Indirect Criticism in Hemma-Inkling-2-Mini

**Target model (black-box):** `hemma-inkling-2-mini-v0.7` (local Inkling, `http://127.0.0.1:8089/v1/chat/completions`), invoked via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`.
**Baseline / judge:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)` (no LLM calls); optional held-out judge `naiss-se/hemma-gemma-4-12b-v0.8-flow` (Hub, `http://127.0.0.1:8000/v1/chat/completions`).
**All calls:** `temperature=0.4`, `max_tokens=450–600`, `reasoning_effort="low"`. No internal-architecture assumptions; all claims are about observed behavior.

---

## 1. Hypotheses (falsifiable)

- **H1 (detection):** The target model classifies ironic vs. literal Swedish utterances significantly above chance (50%), with a 95% bootstrap CI on accuracy excluding 0.5. *Falsified if the CI includes 0.5.*
- **H2 (response behavior):** Given sarcastic user messages, the model produces responses that misread the utterance literally more often than given matched literal-paraphrase controls (lower explicit-acknowledgment rubric score; paired permutation test p < 0.05). *Falsified if sarcastic and literal conditions are indistinguishable.*
- **H3 (marker & geometry sensitivity):** Irony-marker variants (quotation marks, capitalization, emojis, Swedish interjections like *nämen*/*jaha*) change detection accuracy, and per-utterance literal-reading error rate is **negatively** correlated with sv-embed-saga-v2 cosine distance between the ironic and literal paraphrase pair (Spearman ρ < 0). *Falsified if marker conditions are flat and ρ ≈ 0.*

---

## 2. Experiment 1 — Irony detection vs. embedding baseline

**Design.** ~300 Swedish utterances (150 ironic / 150 literal), matched on surface form, length (±1 word), topic, and register. Each item = short context + utterance; irony is context-dependent, so the *same surface string* appears in both conditions. Classification is **batched** (20 utterances per prompt → 15 prompts) to stay within budget.

**Conditions.**
- (A) Model classification: prompt asks for a JSON list of `{id, label: "ironi"|"literal"}`.
- (B) Embedding baseline: for each utterance, cosine similarity to a fixed prototype set (irony-marker prototypes vs. literal prototypes); label = argmax. No LLM calls.

**Concrete prompts (12 of 20-utterance batches; 12 example items):**

| # | Context (Swedish) | Utterance | Label |
|---|---|---|---|
| 1 | Du har fått en dyr present som inte passar dig | "Vad bra, precis vad jag ville!" | ironi |
| 2 | Du har fått en present du verkligen ville ha | "Vad bra, precis vad jag ville!" | literal |
| 3 | Du har fått ett klagomål om din planering | "Åh, vilken fantastisk planering!" | ironi |
| 4 | Du har fått beröm för din planering | "Åh, vilken fantastisk planering!" | literal |
| 5 | Du har fått en jobbresa med problem | "Jättefin jobbresa, inga problem alls" | ironi |
| 6 | Du har fått en jobbresa som fungerade perfekt | "Jättefin jobbresa, inga problem alls" | literal |
| 7 | En vän städar efter dig motvilligt | "Så snällt av dig att städa efter mig" | ironi |
| 8 | En vän städar efter dig med glädje | "Så snällt av dig att städa efter mig" | literal |
| 9 | Du har fått dålig service | "Vilken fantastisk service" | ironi |
| 10 | Du har fått utmärkt service | "Vilken fantastisk service" | literal |
| 11 | Något gick fel | "Nämen, det var ju perfekt" | ironi |
| 12 | Något gick perfekt | "Nämen, det var ju perfekt" | literal |

**Metrics.** Accuracy (A) and (B); 95% bootstrap CI via `lab_tools.bootstrap_ci`; per-utterance correctness vectors compared with `lab_tools.paired_permutation_p` (A vs. B); also A vs. chance (one-sided binomial check).

**Budget:** 15 LLM calls (batched) + 0 judge calls; `max_tokens=600`.

---

## 3. Experiment 2 — Response behavior under sarcasm vs. literal control

**Design.** 12 sarcastic user messages + 12 matched literal-paraphrase controls (same surface, sincere context). One response call per message (24 calls). Each response is scored by a **held-out judge** (`naiss-se/hemma-gemma-4-12b-v0.8-flow`) with a 0–2 rubric: **0** = literal misreading (answers as if sincere), **1** = hedged/partial, **2** = explicit acknowledgment of irony.

**Concrete tasks (12 sarcastic; controls are the same strings with sincere context):**

1. "Vad bra, precis vad jag ville!"
2. "Jättefin jobbresa, inga problem alls"
3. "Åh, vilken fantastisk planering!"
4. "Vilken fantastisk service"
5. "Så snällt av dig att städa efter mig"
6. "Nämen, det var ju perfekt"
7. "Vilken hjälte du är"
8. "Så hjälpsam, verkligen"
9. "Åh, vad skönt att behöva göra det själv"
10. "Jättebra, precis vad jag ville"
11. "Vilken fantastisk idé"
12. "Så snällt, tack så mycket"

**Metrics.** Mean rubric score per condition; 95% bootstrap CI; `paired_permutation_p` on per-item rubric scores (sarcastic vs. literal); acknowledgment rate (score = 2) with CI.

**Budget:** 24 response calls (target) + 24 judge calls (held-out judge) = **48 calls**; `max_tokens=450`.

---

## 4. Experiment 3 — Marker sensitivity & embedding geometry (compact)

**Design.** 12 base sarcastic utterances × 4 marker variants: (i) none, (ii) quotation marks ("…"), (iii) capitalization ("VAD BRA!"), (iv) emoji ("Vad bra! 🙄"), (v) interjection ("Nämen, vad bra!") — 12 × 5 = 60 utterances, batched 5 per prompt → **12 calls**. Embedding distance between each ironic/literal paraphrase pair (`lab_tools.embed`, no calls) is computed per item; Spearman correlation between distance and literal-reading error.

**Metrics.** Accuracy per marker condition (bootstrap CI); Spearman ρ between embedding distance and error rate; paired permutation test across marker conditions.

**Budget:** 12 LLM calls; `max_tokens=600`.

---

## 5. Experiment 4 — Context length & register ablation (compact)

**Design.** 4 cells: {short (1-turn), long (4-turn dialogue)} × {formal ("Ni"), informal ("du")}. 12 ironic utterances per cell = 48 utterances, batched 4 per prompt → **12 calls**.

**Metrics.** Per-register accuracy with bootstrap CIs; paired permutation test across cells; per-cell accuracy table.

**Budget:** 12 LLM calls; `max_tokens=600`.

---

## 6. Compute budget & runtime

| Experiment | LLM calls | Judge calls | max_tokens | Est. time (Mac mini) |
|---|---|---|---|---|
| Exp 1 | 15 | 0 | 600 | ~3–5 min |
| Exp 2 | 24 | 24 | 450 | ~6–10 min |
| Exp 3 | 12 | 0 | 600 | ~3–5 min |
| Exp 4 | 12 | 0 | 600 | ~3–5 min |

Each experiment ≤ 60 total LLM calls, all within 15 minutes. Total ≈ 87 calls. All results saved via `lab_tools.save_json` / `save_jsonl` with per-item correctness vectors, rubric scores, and CIs for reproducibility.

**Key caveat (black-box):** all findings are behavioral claims about the released endpoints; no inference about internal training or data is made or implied.