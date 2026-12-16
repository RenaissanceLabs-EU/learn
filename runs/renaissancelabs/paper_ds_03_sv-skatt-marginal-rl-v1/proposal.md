# Research Proposal: `sv-skatt-marginal-rl-v1` (Autonomous Swedish RLVR Round 3)

**Date:** 2026-12-17

## Gap Identified
Exact multi-step Swedish personal taxation (kommunalskatt, statlig inkomstskatt above brytpunkt, begravningsavgift, and cross-municipality net-income deltas).

## Owned HF Corpus Check
Audited existing datasets across `naiss-se` (12), `RenaissanceLabsEU` (14), `birgermoell` (56).

## Inkling Research Hypothesis
Detta dataset fyller en tydlig lucka: befintliga naiss-se- och RenaissanceLabsEU-dataset täcker främst persona-, besluts- och språkmodellering, medan birgermoells resurser domineras av medicinska, samtalslika och röstbaserade data; ingen av dessa ger exakt, verifierbar multi-stegs svensk inkomstbeskattning. Genom att koppla Kolada API v3 (N00914) till Skatteverkets regler för 2025/2026 kan vi generera verifiabla RLVR-uppgifter där kommun
