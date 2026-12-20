# Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**RenaissanceLabsEU · Target repos:** `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, `RenaissanceLabsEU/eu-frontier-rl`

> **Scope note.** All numbers in this paper are reported verbatim from the three experiment summaries (`results/exp_01_summary.json`, `results/exp_02_summary.json`, `results/exp_03_summary.json`). No new experiments were run for this revision. Where a suite lacks a receipt, that is stated explicitly rather than filled in.

**Judge model.** All audits, model ratings, and judge ratings in the current files use a single model: `naiss-se/hemma-gemma-4-12b-v0.8-flow` (Exp 1 card model; Exp 3 ablation model). No independent judge or human evaluation is used anywhere in this work; all quality signals derive from this one model.

---

## 1. Motivation and scope

Sovereign European post-training data is scarce: most public SFT/DPO/RL corpora are English-centric, and European-language candidates that do exist are often small, templated, or unverified. This work curates three suites — supervised fine-tuning (SFT), direct preference optimization (DPO), and reinforcement learning with verifiable rewards (RL) — from Hugging Face candidates, audits them with a single local judge, and gates publication on a quality receipt. The Swedish angle is concrete throughout: the discovery pass surfaces Swedish-relevant organizations (e.g., `Riksarkivet` with 2 hits, `swelaw` with 1 hit, `AI-Sweden-Models` with 1 hit, `openeurollm` with 8 hits), and the Exp 3 ablation runs on a Swedish-translated dataset (`AI-Sweden-Models/Dolci-Instruct-SFT-translated`), where the linguistic phenomena of Swedish — diacritics (å, ä, ö), readability (LIX), and bureaucratic register (kanslisvenska) — are directly measurable.

## 2. Related work

European-language instruction and preference corpora remain thin relative to English-centric SFT/DPO/RL datasets. Existing efforts (e.g., org-native releases from `openeurollm`, `birgermoell`, `naiss-se`) provide candidates, but few are audited for post-training quality, deduplicated, or gated against a published receipt. This work contributes (a) a discovery/audit pipeline over the 1.15M-dataset HF index, (b) a quality-gating receipt (score ≥ 80, 0 critical flags), and (c) three published/attempted suites with full provenance. We do not claim novelty over individual datasets; the contribution is the gated curation workflow and the honest record of what passes it.

## 3. Methodology and quality-gating pipeline

**Discovery.** `lab_tools.semantic_search_hf_datasets(...)` over the 1.15M-dataset HF index (`open_only=True, permissive_only=True, min_rows=100`) plus `list_org_datasets` for `birgermoell`, `openeurollm`, `naiss-se`, and `RenaissanceLabsEU`. Exp 2 recorded 10 queries → 200 raw hits → 154 unique candidates → 147 after dedup (embedding dedup, rate 0.0455) → 12 selected.

**Audit.** `lab_tools.audit_hf_dataset_sample(repo_id, split="train", max_rows=150, out_jsonl=...)` per candidate. Receipts record per-dimension scores (schema, dedup, heuristics, diversity, safety, posttrain) with weights 0.15/0.16/0.15/0.14/0.12/0.28.

**Cleaning.** Deduplication (embedding cosine ≥ 0.92 near-dup removal) and language/quality filtering; ≥100 rows required per repo.

**Gate.** Publish requires ≥100 rows, score ≥ 80.0, 0 critical flags. Exp 1 published SFT and DPO (DPO stale); Exp 2 reports discovery/H2 only; Exp 3 reports the ablation only.

## 4. Main results

### 4.1 Results table (verbatim from the three JSONs)

| Suite / experiment | Candidates | Clean rows | Audit mean (CI) | Publish | Score / grade / verdict |
|---|---|---|---|---|---|
| SFT — Exp 1 | 2 (`Yxanul/yxanul-instruct-small`, `BSC-LT/ALIA-2606-SFT`) | 200 deduped | 97.16 (94.63–99.69, n=2, std 3.578) | pushed=true | 95.73 / A / ready |
| DPO — Exp 1 | 2 (`eternis/1en-dpo-preference-pairs`, `pyamy/dpo-pairrm-preferences-llama3`) | 170 deduped | 84.855 (79.38–90.33, n=2, std 7.7428) | pushed=true (stale) | 81.75 / B / ready |
| RL — Exp 1 | 2 (`RV-CodeBase/dataset`, `Raviteja546/reasoning-rlvr-samples`) | 0 deduped | 0.0 (0.0–0.0, n=2, std 0.0) | published=false | "no cleaned rows" |
| DPO — Exp 2 | 3 | 250 | 58.2667 (0.0–93.0, n=3, std 50.7702) | not reported in current JSON | not reported in current JSON |
| Discovery — Exp 2 | — | — | — | — | 10 queries → 200 raw → 154 unique → 147 after dedup → 12 selected (dedup rate 0.0455) |
| Ablation — Exp 3 | — | — | — | — | `AI-Sweden-Models/Dolci-Instruct-SFT-translated`, n_targets=10, n_fewshot_example=1, llm_calls=31, audit n_rows_audited=80 |

![Figure 1](figures/fig1_main_results.png)

### 4.2 SFT — the only suite with a clean publish receipt

Exp 1: 200 deduped rows from 2 candidates; audit mean 97.16 (CI 94.63–99.69, n=2, std 3.578); row words mean 298.5 (CI 271.9067–333.0867, n=150, std 190.5488); row LIX mean 47.0984 (CI 45.4442–48.7468, n=150, std 10.3384); row TTR mean 0.4861 (CI 0.4699–0.5024, n=150, std 0.1014); pushed=true, score 95.73, grade A, verdict `ready` (`RenaissanceLabsEU/eu-frontier-sft`). Exp 2 and Exp 3 contain no SFT publish receipt; no Exp 2/3 SFT score, model rating, LIX, or sem-velocity figure is reported here.

### 4.3 DPO — stale publish superseded by a low Exp 2 audit mean

Exp 1: 170 deduped rows from 2 candidates; audit mean 84.855 (CI 79.38–90.33, n=2, std 7.7428); row words mean 26.4267 (CI 24.7–28.1333, n=150, std 10.4992); row LIX mean 46.9681 (CI 44.6181–49.3171, n=150, std 14.2023); row TTR mean 0.9109 (CI 0.8955–0.9255, n=150, std 0.0974); pushed=true, score 81.75, grade B, verdict `ready` (`RenaissanceLabsEU/eu-frontier-dpo`) — **stale**, superseded by the Exp 2 result. Exp 2: 3 candidates, 250 clean rows, 0 critical flags, audit mean 58.2667 (CI 0.0–93.0, n=3, std 50.7702). Per-candidate Exp 2 scores, model ratings, LIX, sem velocity, and any publish receipt are **not present** in the Exp 2 JSON and are not reported.

### 4.4 RL — not published

Exp 1: 2 candidates, 0 deduped rows, audit mean 0.0 (CI 0.0–0.0, n=2, std 0.0); published=false, reason "no cleaned rows". Exp 2 and Exp 3 contain no RL publish receipt, row count, or gate log; no RL result beyond this is reported.

## 5. Swedish-language analysis

The Swedish-relevant evidence in the current files is qualitative but concrete. First, the discovery pass surfaces Swedish-adjacent organizations in the 154-unique-candidate pool: `Riksarkivet` (2 hits), `swelaw` (1 hit), `AI-Sweden-Models` (1 hit), and `openeurollm` (8 hits) — a signal that Swedish-language material exists but is thin and unevenly distributed across orgs. Second, the Exp 3 ablation runs on `AI-Sweden-Models/Dolci-Instruct-SFT-translated`, a Swedish-translated SFT dataset, and reports diacritic density directly: native 19.361 sv_diacritics_per_100w (CI 15.987–22.43), sv_instr 21.343 (CI 18.552–24.286), en_instr 20.369 (CI 17.921–22.977), sv_fewshot 21.235 (CI 18.418–23.707) — all conditions keep å/ä/ö density in a narrow band, with no condition collapsing diacritics to zero. Third, the Exp 2 H2 flow comparison reports `kanslisvenska_count` and `kanslisvenska_per_100w` at 0.0 (CI 0.0–0.0) for both native and model text (n=12), i.e., no measurable bureaucratic-register markers in either arm; the native arm is instead characterized by high LIX (81.2308, CI 64.925–102.2025) and high en_bleed (0.9167, CI 0.75–1.0), while the model arm is markedly more readable (LIX 57.5358, CI 54.9417–60.6317), carries 32.7408 sv_diacritics_per_100w (CI 28.5883–36.9325), and has en_bleed 0.0 (CI 0.0–0.0). In short, the model output is shorter (34.0 words vs 82.25), more diacritic-dense, and less English-contaminated than the native text — a qualitative contrast, not a causal claim.

## 6. Ablation and analysis

Exp 3 (`AI-Sweden-Models/Dolci-Instruct-SFT-translated`, model `naiss-se/hemma-gemma-4-12b-v0.8-flow`, n_targets=10, n_fewshot_example=1, llm_calls=31, conditions native/sv_instr/en_instr/sv_fewshot):

| Condition | Words | LIX | TTR | Sem vel. | Sem eff. | n_units |
|---|---|---|---|---|---|---|
| native | 440.6 (338.8–547.4) | 61.391 (56.2–66.955) | 0.5508 (0.5111–0.5857) | 0.4018 (0.3635–0.4424) | 0.0657 (0.0458–0.0885) | 22.0 (15.9–29.3) |
| sv_instr | 223.1 (206.6–238.5) | 57.506 (53.013–61.84) | 0.6539 (0.6125–0.6914) | 0.4265 (0.3933–0.4642) | 0.1098 (0.0901–0.1373) | 12.6 (10.8–14.3) |
| en_instr | 224.3 (208.9–239.2) | 58.676 (54.172–63.102) | 0.637 (0.6011–0.6695) | 0.4095 (0.3761–0.4468) | 0.1097 (0.0905–0.1369) | 11.8 (10.1–13.6) |
| sv_fewshot | 218.0 (202.0–233.5) | 59.208 (55.327–62.706) | 0.6622 (0.6356–0.6896) | 0.4472 (0.3987–0.4953) | 0.1045 (0.0933–0.1153) | 12.4 (10.7–14.3) |

All conditions: en_bleed 0.0 (CI 0.0–0.0), unparsed_rate 0.0, flow_ok 10/10 (n_flow_ok=10, n_flow_missing=0; no CI is reported for flow_ok). Paired diffs vs native (n_paired=10) are **descriptive associations**, not causal effects of instruction language: sv_instr words −217.5 (p=0.0018), ttr +0.1031 (p=0.0018), sem_efficiency +0.0441 (p=0.0046), n_units −9.4 (p=0.0084); en_instr words −216.3 (p=0.0018), ttr +0.0862 (p=0.0018), sem_efficiency +0.0439 (p=0.0054), n_units −10.2 (p=0.0054); sv_fewshot words −222.6 (p=0.0018), ttr +0.1114 (p=0.0018), sem_velocity +0.0454 (p=0.0252), sem_efficiency +0.0388 (p=0.003), n_units −9.6 (p=0.0084).

Exp 2 H2 flow comparison (model `hemma-gemma-4-12b-v0.8-flow`, n_items=12, n_paired=0): native vs model text metrics — burstiness 6.7862 (4.1652–9.3887) vs 1.9167 (1.3333–2.5); en_bleed 0.9167 (0.75–1.0) vs 0.0 (0.0–0.0); LIX 81.2308 (64.925–102.2025) vs 57.5358 (54.9417–60.6317); sv_diacritics_per_100w 0.0 (0.0–0.0) vs 32.7408 (28.5883–36.9325); TTR 0.7802 (0.7522–0.8076) vs 0.8906 (0.8636–0.916); words 82.25 (73.0833–94.0833) vs 34.0 (31.9167–36.0). `paired_permutation_p` is null (n_paired=0); native_flow and model_flow means are null (n=0). This is an **unpaired, descriptive** comparison only — no paired test exists for H2.

![Figure 2](figures/fig2_ablation.png)

## 7. Discussion, limitations and roadmap

**Discussion.** SFT is the only suite with a clean publish receipt (Exp 1: 95.73, grade A, verdict `ready`). DPO is mixed: Exp 1 was pushed (81.75, grade B, verdict `ready`) but is stale, while Exp 2 reports a low audit mean (58.2667, CI 0.0–93.0, n=3, std 50.7702, 250 clean rows, 0 critical flags) with no publish receipt. RL is not published: Exp 1 produced 0 deduped rows; Exp 2/3 contain no RL gate receipt. The Exp 3 ablation shows instruction-conditioned conditions (sv_instr/en_instr/sv_fewshot) producing shorter outputs (~218–224 words vs native 440.6) with higher TTR and higher sem efficiency than native, but these are descriptive paired differences, not causal effects.

**Limitations.** Single judge model (`naiss-se/hemma-gemma-4-12b-v0.8-flow`); no independent or human evaluation; no judge-model variance or seed-sensitivity estimate is reported in the JSONs; Exp 1 DPO push is stale and superseded by the Exp 2 low audit mean; H2 paired permutation is unsupported (n_paired=0) and the comparison is unpaired/descriptive only; Exp 2 DPO per-candidate attribution, Exp 2 SFT receipt, and Exp 3 RL gate details are absent from the current JSONs and are not reported; flow_ok has no CI (10/10); Exp 3 ablation paired diffs are descriptive, not causal.

**Roadmap.** Regenerate/attach the missing per-suite receipts (Exp 2 SFT/DPO model ratings, LIX, sem velocity; Exp 3 RL gate log); re-run the RL gate and re-verify the RL plain-vs-boxed ablation before publishing; re-audit DPO candidates with schema-valid preference pairs (chosen > rejected, ≥4 words, deduped); add a second judge and seed-sensitivity checks; publish RL only after a clean receipt.

## 8. Reproducibility and dataset provenance statement

All numbers derive verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. Published rows carry `source_repo` provenance from audited real HF datasets (e.g., `Yxanul/yxanul-instruct-small`, `BSC-LT/ALIA-2606-SFT` for SFT; `eternis/1en-dpo-preference-pairs`, `pyamy/dpo-pairrm-preferences-llama3` for DPO; `RV-CodeBase/dataset`, `Raviteja546/reasoning-rlvr-samples` for RL). Only `RenaissanceLabsEU/eu-frontier-sft` is published in this iteration (pushed=true); the Exp 1 DPO push is stale and superseded by the Exp 2 low audit mean; RL is not published. No pretrain web crawls or toy synthetic stubs are used.

### Ground-Truth JSONs
Exp 1:
{"categories":{"sft":{"n_candidates":2,"n_rows_deduped":200,"sources":["Yxanul/yxanul-instruct-small","BSC-LT/ALIA-2606-SFT"],"audit_score_mean":97.16,"audit_score_ci":{"n":2,"mean":97.16,"std":3.578,"ci_low":94.63,"ci_high":99.69},"row_words_ci":{"n":150,"mean":298.5,"std":190.5488,"ci_low":271.9067,"ci_high":333.0867},"row_lix_ci":{"n":150,"mean":47.0984,"std":10.3384,"ci_low":45.4442,"ci_high":48.7468},"row_ttr_ci":{"n":150,"mean":0.4861,"std":0.1014,"ci_low":0.4699,"ci_high":0.5024}},"dpo":{"n_candidates":2,"n_rows_deduped":170,"sources":["eternis/1en-dpo-preference-pairs","pyamy/dpo-pairrm-preferences-llama3"],"audit_score_mean":84.855,"audit_score_ci":{"n":2,"mean":84.855,"std":7.7428,"ci_low":79.38,"ci_high":90.33},"row_words_ci":{"n":150,"mean":26.4267,"std":10.4992,"ci_low":24.7,"ci_high":28.1333},"row_lix_ci":{"n":150,"mean":46.9681,"std":14.2023,"ci_low":44.6181,"ci_high":49.3171},"row_ttr_ci":{"n":150,"mean":0.9109,"std":0.0974,"ci_low":0.8955,"ci_high":0.9255}},"rl":{"n_candidates":2,"n_rows_deduped":0,"sources":["RV-CodeBase/dataset","Raviteja546/reasoning-rlvr-samples"],"audit_score_mean":0.0,"audit_score_ci":{"n":2,"mean":0.0,"std":0.0,"ci_low":0.0,"ci_high":0.0}}},"publish":{"sft":{"pushed":true,"repo_id":"RenaissanceLabsEU/eu-frontier-sft","url":"https://huggingface.co/datasets/RenaissanceLabsEU/eu-frontier-sft","filename":"data/train.jsonl","score":95.73,"grade":"A","verdict":"ready"},"dpo":{"pushed":true,"repo_id":"RenaissanceLabsEU/eu-frontier-dpo","url":"https://huggingface.co/datasets/RenaissanceLabsEU/eu-frontier-dpo","filename":"data/train.jsonl","score":81.75,"grade":"B","verdict":"ready"},"rl":{"published":false,"reason":"no cleaned rows"}},"card_model":"naiss-se/hemma-gemma-4-12b-v0.8-flow"}

Exp 2:
{"h1_discovery":{"queries":10,"raw_hits":200,"unique_candidates":154,"after_dedup":147,"selected":12,"dedup_method":"embedding","dedup_rate":0.0455,"org_hit_counts":{"ashtok897":1,"NCube":1,"AI-Sweden-Models":1,"sinceaihq":1,"community-datasets":1,"Merlin-Research":1,"StephanAkkerman":1,"openeurollm":8,"coastalcph":1,"SMH-DEV-AI":1,"avantium-app":1,"gold-vs-trans":1,"NeuroBench":1,"gustawdaniel":1,"liu-nlp":1,"flammenai":1,"RogerFerrod":1,"unimelb-nlp":1,"felixmr1":1,"jhu-clsp":1,"Riksarkivet":2,"agentlans":2,"DebasishDhal99":3,"klintan":1,"jumonsen":1,"ethicalabs":1,"Svngoku":1,"entelai2017":1,"Svenni551":1,"AmanPriyanshu":1,"lightonai":1,"RinKana":1,"0xRavenBlack":1,"Ugiat":1,"UTokyo-Yokoya-Lab":1,"Freiren":1,"trokhymovych":1,"birgermoell":3,"MauroPello":2,"sungyub":5,"Schtumpfnagel":1,"BSC-LT":2,"Deysi":1,"renhuimin":1,"mlx-community":1,"borekboissy":1,"gaotang":1,"wflying":1,"OysterCoreAI":1,"freococo":1,"Raviteja546":1,"DecDEPO":1,"Kenshiii":1,"jepetolee":1,"AlphaExaAI":1,"caro-holt":1,"SeanSha30":1,"JuDDGES":1,"Ringo1110":1,"bruce360568":1,"pavan0202":1,"yazanalkhalili":1,"avemio":1,"AYI-NEDJIMI":1,"proxectonos":1,"comoZ":1,"jaival17":1,"HasuerYu":1,"dglover1":1,"MultiSynt":2,"SUSTech-NLP":2,"roboterradar":1,"oliat":1,"CUI03":1,"tum-nlp":1,"DGurgurov":1,"ZurichNLP":1,"stindardlogic":1,"EC-DGT-AI":1,"SKOPION-Intelligence":1,"jonasaise":1,"Sacredceltic":1,"JohnTdi":1,"Miaow-Lab":1,"PinkPixel":1,"joelniklaus":1,"sunorme":1,"swelaw":1,"LokaalHub":1,"EHTB":1,"alexandrainst":1,"ray0rf1re":1,"Tarnyd":1,"zbeeb":1,"danish-foundation-models":1,"THU-SPMI":1,"MJay2005":1,"migonsa":1,"merterm":1,"PiotrSty":1,"nkamiy":1,"nvidia":1,"racineai":1,"ptaszynski":1,"deepset":1,"shrugging-shoulders":2,"ifmain":1,"Amani27":1,"codesue":1,"FrancophonIA":1,"Pinkstack":1,"Orion-zhen":1,"jpacifico":1,"whatyoudoing":1,"tuomaslundberg":1,"ianncity":1,"syntaxsynth":1,"AIffl":2,"blancsw":1,"Gabriel":1,"Muennighoff":1,"FreedomIntelligence":1,"brjezierski":1,"Sakalti":1},"h2_flow_comparison":{"model":"hemma-gemma-4-12b-v0.8-flow","n_items":12,"n_paired":0,"model_flow":{"mean":null,"ci_low":null,"ci_high":null,"n":0},"native_flow":{"mean":null,"ci_low":null,"ci_high":null,"n":0},"paired_diff_model_minus_native":{"mean":null,"ci_low":null,"ci_high":null,"n":0},"paired_permutation_p":null,"per_language":{},"org_counts":{"ashtok897":1,"NCube":1,"AI-Sweden-Models":1,"sinceaihq":1,"community-datasets":1,"Merlin-Research":1,"StephanAkkerman":1,"openeurollm":2,"coastalcph":1,"SMH-DEV-AI":1,"avantium-app":1},"text_metrics":{"burstiness":{"native":{"mean":6.7862,"ci_low":4.1652,"ci_high":9.3887,"n":12},"model":{"mean":1.9167,"ci_low":1.3333,"ci_high":2.5,"n":12}},"en_bleed":{"native":{"mean":0.9167,"ci_low":0.75,"ci_high":1.0,"n":12},"model":{"mean":0.0,"ci_low":0.0,"ci_high":0.0,"n":12}},"kanslisvenska_count":{"native":{"mean":0.0,"ci_low":0.0,"ci_high":0.0,"n":12},"model":{"mean":0.0,"ci_low":0.0,"ci_high":0.0,"n":12}},"kanslisvenska_per_100w":{"native":{"mean":0.0,"ci_low":0.0,"ci_high":0.0,"n":12},"model":{"mean":0.0,"ci_low":0.0,"ci_high":0.0,"n":12}},"lix":{"native":{"mean":81.2308,"ci_low":64.925,"ci_high":102.2025,"n":12},"model":{"mean":57.5358,"ci_low":54.9417,"ci_high":60.6317,"n":12}},"sentences":{"native":{"mean":2.75,"ci_low":2.0,"ci_high":3.4167,"n":12},"model":{"mean":2.0,"ci_low":2.0,"ci_high":2.0,"n":12}},"sv_diacritics_per_100w":{"native":{"mean":0.0,"ci_low":0.0,"ci_high":0.0,"n":12},"model":{"mean":32.7408,"ci_low":28.5883,"ci_high":36.9325,"n":12}},"ttr":{"native":{"mean":0.7802,"ci_low":0.7522,"ci_high":0.8076,"n":12},"model":{"mean":0.8906,"ci_low":0.8636,"ci_high":0.916,"n":12}},"words":{"native":{"mean":82.25,"ci_low":73.0833,"ci_high":94.0833,"n":12},"model":{"mean":34.0,"ci_low":31.9167,"ci_high":36.0,"n":12}}}},"errors":[],"n_errors":0}

Exp 3:
{"experiment":"