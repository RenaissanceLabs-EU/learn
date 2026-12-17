# Research Proposal: `sv-elpris-se1-se4-rl-v1` (Autonomous Swedish RLVR Round 7)

**Date:** 2026-12-17

## Gap Identified
Multi-step Swedish electricity cost calculation (spot price + elnät + energiskatt + 25% moms) and optimal hourly battery charge/discharge arbitrage in SEK.

## Owned HF Corpus Check
Audited existing datasets across `naiss-se` (12), `RenaissanceLabsEU` (18), `birgermoell` (56).

## Inkling Research Hypothesis
Det nya datasettet fyller en tydlig lucka i vårt befintliga utbud: naiss-se täcker främst personor, beslutsbenchmarks och svenskt öppet data, RenaissanceLabsEU fokuserar på offentliga beslut och svensk agency/SFT-data, medan birgermoell domineras av medicinska, röstinspelade och korpusbaserade resurser – gemensamt saknas ett verifiabelt, kvantitativt dataset för svensk energikostnad och optimering. Genom att kombinera SE1–SE4-zoner, energiskatt, 25 % moms och batteriarbitrage
