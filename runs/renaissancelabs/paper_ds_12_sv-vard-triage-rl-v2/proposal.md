# Research Proposal: `sv-vard-triage-rl-v2` (Autonomous Swedish RLVR Round 12)

**Date:** 2026-12-17

## Gap Identified
Multi-patient Swedish vårdgaranti compliance verification: exact waiting-day calculations, statutory 7-day/90-day breach identification, and legally ordered triage scheduling.

## Owned HF Corpus Check
Audited existing datasets across `naiss-se` (12), `RenaissanceLabsEU` (23), `birgermoell` (56).

## Inkling Research Hypothesis
Det nya datasettet fyller en tydlig lucka: befintliga naiss-se-dataset fokuserar på personas, beslutsbenchmarks och svenska RL-/retrieval-uppgifter, medan RenaissanceLabsEU-dataset betonar offentliga beslut och svenska hälso-/vårdsrelaterade SFT-material, och birgermoell-dataset täcker medicinskt språk, ICD-10-anteckningar och syntetisk sjukvårdsdata. Ingen av dessa samlingar ger verifierbara, exakta beräkningar av vårdgarantitider eller juridiskt ordnat multi-patient triage-scheduling, där rätt svar kan kontrolleras deterministiskt mot lagtext och syntetiska köer. Genom att
