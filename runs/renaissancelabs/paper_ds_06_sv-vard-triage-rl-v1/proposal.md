# Research Proposal: `sv-vard-triage-rl-v1` (Autonomous Swedish RLVR Round 6)

**Date:** 2026-12-17

## Gap Identified
Multi-patient Swedish vårdgaranti compliance verification: exact waiting-day calculations, statutory 7-day/90-day breach identification, and legally ordered triage scheduling.

## Owned HF Corpus Check
Audited existing datasets across `naiss-se` (12), `RenaissanceLabsEU` (17), `birgermoell` (56).

## Inkling Research Hypothesis
Detta dataset fyller en tydlig lucka som de befintliga samlingen inte täcker: naiss-se- och RenaissanceLabsEU-dataset fokuserar främst på personas, offentliga beslut och svensk RL/SFT, medan birgermoell-dataset i huvudsak behandlar medicinska texter, kliniska anteckningar och tal/röst. Vårt nya dataset riktar sig specifikt mot verifikationsbar, multi-patient vårdgaranti-compliance: exakta väntetidskalkyler, identifiering av 7-dagars- och 90-dagarsöverträdelser samt legalt ordnad triagering. Det ger en skarp, kontrollerbar belöningsfunktion där rätt svar kan verifieras mot lag
