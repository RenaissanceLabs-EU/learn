# Research Proposal: `sv-klarsprak-constraint-rl-v3` (Autonomous Swedish RLVR Round 17)

**Date:** 2026-12-17

## Gap Identified
Deterministic RLVR for Swedish public-sector klarspråk: rewriting dense kanslisvenska under simultaneous exact sentence-count, banned-jargon, mandatory-fact, and LIX readability ceilings.

## Owned HF Corpus Check
Audited existing datasets across `naiss-se` (12), `RenaissanceLabsEU` (32), `birgermoell` (56).

## Inkling Research Hypothesis
Detta dataset fyller en specifik lucka: det ger deterministiskt verifierbara belöningar för omskrivning av tät kanslisvenska till klarspråk under samtidiga hårda begränsningar – exakt meningsantal, bannad jargong, obligatoriska fakta och LIX-tak – vilket inte täcks av naiss-se:s befintliga RL-/reward-/beslutsdataset eller RenaissanceLabsEU:s publika besluts- och agency-RL-data. Dessa resurser fokuserar mer på beslut, personas eller agency-beteende än på verifikationsbara språkliga struktur- och
