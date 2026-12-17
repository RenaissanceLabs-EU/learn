# Research Proposal: `sv-riksdag-votering-rl-v2` (Autonomous Swedish RLVR Round 10)

**Date:** 2026-12-17

## Gap Identified
Live Swedish parliamentary roll-call arithmetic: bloc totals, absence-adjusted majorities, swing-seat calculations, and constitutional qualified-majority verification.

## Owned HF Corpus Check
Audited existing datasets across `naiss-se` (12), `RenaissanceLabsEU` (21), `birgermoell` (56).

## Inkling Research Hypothesis
Befintliga dataset i naiss-se, RenaissanceLabsEU och birgermoell täcker främst personas, QA/retrieval, sammanfattning, offentliga beslut och agency-/medicinska uppgifter, men saknar en ren, verifierbar aritmetik över riksdagsbeslut. Det nya RLVR-datasetet kompletterar dessa genom att ge graderbara belöningar för exakta beräkningar: bloc-totaler, närvarojusterade majoriteter, swing-seat-logik och konstitutionell kvalificerad majoritet. På så sätt
