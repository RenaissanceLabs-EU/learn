# Research Proposal: `sv-skatt-marginal-rl-v3` (Autonomous Swedish RLVR Round 15)

**Date:** 2026-12-17

## Gap Identified
Exact multi-step Swedish personal taxation (kommunalskatt, statlig inkomstskatt above brytpunkt, begravningsavgift, and cross-municipality net-income deltas).

## Owned HF Corpus Check
Audited existing datasets across `naiss-se` (12), `RenaissanceLabsEU` (26), `birgermoell` (56).

## Inkling Research Hypothesis
Detta dataset fyller en tydlig lucka: våra befintliga resurser i naiss-se, RenaissanceLabsEU och birgermoell täcker främst personas, besluts- och agentuppgifter, akademiska/språkliga korpora och medicinska/röstdata, men inte exakt, verifierbar svensk personlig beskattning med flera beroende steg. Genom att koppla Kolada API v3 (N00914) till Skatteverkets regler för 2025/2026 kan vi generera uppgifter där kommunalskatt, statlig inkomstskatt över brytpunkt, begravningsavgift och kommunöverskridande nettolöne-/inkomstskillnader har en
