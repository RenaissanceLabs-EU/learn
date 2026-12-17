# Research Proposal: `sv-kommun-index-opt-rl-v2` (Autonomous Swedish RLVR Round 8)

**Date:** 2026-12-17

## Gap Identified
Multi-criteria municipal ranking with hard eligibility filtering and weighted composite scoring grounded in live CC0 Kolada API v3 statistics.

## Owned HF Corpus Check
Audited existing datasets across `naiss-se` (12), `RenaissanceLabsEU` (19), `birgermoell` (56).

## Inkling Research Hypothesis
Det nya datasettet fyller en tydlig lucka mellan våra befintliga resurser: naiss-se:s svenska besluts- och medborgarindex-dataset samt RenaissanceLabsEU:s swedish-public-decisions-v1 och svenska-agency-rl-v1 fokuserar på besluts- och agens-resonemang, men saknar en verifierbar, multikriterie-rankning där hårda exkluderingskriterier och viktade sammansatta poäng beräknas deterministiskt mot levande statistik. Genom att förankra uppgifterna
