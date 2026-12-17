# Research Proposal: `sv-skatt-marginal-rl-v2` (Autonomous Swedish RLVR Round 9)

**Date:** 2026-12-17

## Gap Identified
Exact multi-step Swedish personal taxation (kommunalskatt, statlig inkomstskatt above brytpunkt, begravningsavgift, and cross-municipality net-income deltas).

## Owned HF Corpus Check
Audited existing datasets across `naiss-se` (12), `RenaissanceLabsEU` (20), `birgermoell` (56).

## Inkling Research Hypothesis
Det nya dataset:et fyller en tydlig lucka: befintliga naiss-se-, RenaissanceLabsEU- och birgermoell-samlingar täcker främst personas, beslut, agency, korpora och medicinska/språkliga uppgifter, men inte exakt multi-step svensk personbeskattning med verifierbara numeriska svar. Genom att koppla kommunalskatt, statlig inkomstskatt över brytpunkt, begravningsavgift och kommunvisa nettolöne-/inkomstskillnader till Kolada API v3 (N00914) och Skatteverkets regler 2025/2026 (CC0-1.0) ger vi ett RLVR-mål där rätt svar kan kontrolleras deterministiskt. Det kompletterar bef
