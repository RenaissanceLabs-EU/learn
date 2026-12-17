# Research Proposal: `sv-elpris-se1-se4-rl-v2` (Autonomous Swedish RLVR Round 13)

**Date:** 2026-12-17

## Gap Identified
Multi-step Swedish electricity cost calculation (spot price + elnät + energiskatt + 25% moms) and optimal hourly battery charge/discharge arbitrage in SEK.

## Owned HF Corpus Check
Audited existing datasets across `naiss-se` (12), `RenaissanceLabsEU` (24), `birgermoell` (56).

## Inkling Research Hypothesis
Det nya datasettet fyller en tydlig lucka: våra befintliga resurser i naiss-se, RenaissanceLabsEU och birgermoell täcker främst språk, beslut, persona, akademisk/offentlig text och medicinskt/samtalsstöd, medan detta dataset fokuserar på flerstegs numerisk resonemang med exakt verifierbar lösning i svensk energikontext. Genom att koppla spotpris, elnät, energiskatt, 25 % moms och batteriarbitrage i SE1–SE4 ger det en kontrollerad miljö där belöningen kan beräknas deterministiskt, vilket passar RLVR-träning bättre än öppna textuppgifter. Det kompletterar därmed
