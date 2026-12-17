# Research Proposal: `sv-klarsprak-constraint-rl-v1` (Autonomous Swedish RLVR Round 5)

**Date:** 2026-12-17

## Gap Identified
Deterministic RLVR for Swedish public-sector klarspråk: rewriting dense kanslisvenska under simultaneous exact sentence-count, banned-jargon, mandatory-fact, and LIX readability ceilings.

## Owned HF Corpus Check
Audited existing datasets across `naiss-se` (12), `RenaissanceLabsEU` (16), `birgermoell` (56).

## Inkling Research Hypothesis
Det nya datasettet fyller luckan mellan befintliga resurser genom att ge ett deterministiskt, verifierbart belöningssignal för klarspråks-omskrivning snarare än bara stil- eller beslutsdata. naiss-se täcker personas, belöning och RL/beslutsbenchmarks, medan RenaissanceLabsEU har offentliga beslut och agency-RL/SFT; båda saknar en gemensam uppgift där exakt meningsantal, bannad jargong, obligatoriska fakta och LIX-tak måste upp
