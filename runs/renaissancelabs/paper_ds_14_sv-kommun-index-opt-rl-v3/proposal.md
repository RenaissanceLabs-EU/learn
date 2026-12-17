# Research Proposal: `sv-kommun-index-opt-rl-v3` (Autonomous Swedish RLVR Round 14)

**Date:** 2026-12-17

## Gap Identified
Multi-criteria municipal ranking with hard eligibility filtering and weighted composite scoring grounded in live CC0 Kolada API v3 statistics.

## Owned HF Corpus Check
Audited existing datasets across `naiss-se` (12), `RenaissanceLabsEU` (25), `birgermoell` (56).

## Inkling Research Hypothesis
Det nya datasettet kompletterar naiss-se:s befintliga besluts- och medborgarindex-resurser genom att flytta fokus från enskilda beslut eller generella öppna data till en flerkriterie-ranking över kommuner där svaret är exakt verifierbart mot live-statistik. Till skillnad från RenaissanceLabsEU:s publika besluts- och myndighets-RL-dataset, som i huvudsak testar beslutsfattande och agenter, lägger det här till en explicit kombination av hårda eligibilitetsfilter
