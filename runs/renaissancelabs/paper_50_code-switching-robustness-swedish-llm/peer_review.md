1. **Title/abstract overclaim generation.** The title and H3 promise generation behavior, but no generation-language, compliance, or self-consistency metrics exist in any summary. The abstract correctly says H3 is untestable; the title/H3 framing should be narrowed to understanding/embedding geometry or H3 removed.

2. **Exp 1 Spearman rho = 1.0 is mathematically inconsistent.** Accuracy is flat (0.5 at all four densities), so density-vs-accuracy correlation is undefined/zero, not 1.0. The paper flags this but still cites it; report it as undefined/buggy and drop it from the results table.

3. **p = 0.0 reported for Exp 2 Spearman (density vs cosine).** A literal p = 0.0 is not a valid reported value; report as p < 0.001 and note the 4-point sample makes this fragile.

4. **Missing CIs for paired differences.** Exp 1 (0.0 vs 0.5/0.25), Exp 3 (0.5833 accuracy diff; 39.8 confidence diff), and Exp 2 (0.4004 cosine diff) are reported with p-values only, no CIs. Add bootstrap CIs or paired-difference intervals.

5. **No multiple-comparison correction.** Many paired tests (accuracy, confidence, cosine, silhouette, EN-neighbor) are reported without correction; p = 0.0513 for EN-neighbor fraction is marginal and should not be called significant.

6. **Confidence units unclear.** Values like 96.1667 / 97.3 / 57.5 are presumably percentages; state units and whether ECE is on the same scale.

7. **Two divergent understanding designs are not reconciled.** Exp 1 (flat, p = 1.0) vs Exp 3 (strong gradient, p = 0.0154) differ in design/task; the paper calls them complementary but does not explain why. Add a design-difference table or a unified understanding protocol before treating Exp 3 as “the” H1 result.

8. **Causal wording.** “Code-switched Swedish becomes less similar” and “accuracy degrades” are causal-sounding; the design is controlled injection, so phrase as “under this injection,” and note that Exp 1 contradicts the causal reading.

9. **H2 “cluster separation” component is not supported.** Silhouette rho = 0.4, p = 0.6 and centroid distance 0.732 are not density-sensitive; the paper acknowledges this but the H2 bullet still lists “less cluster-separated” as a hypothesis—mark it as unsupported.

10. **Small samples and no natural code-switching.** n = 12 (understanding), n = 16 sentences / 64 embeddings (geometry); no natural-code-switching validation, no calibration of confidence beyond ECE, no latency/ECE interpretation. Add explicit limitations and a natural-data follow-up.

11. **Reproducibility gap.** Figures are referenced but not verified; state whether figures are generated from the JSONs and include the exact commands/seeds.

12. **Fixes:** remove/relabel H3 and the generation title; fix/drop Exp 1 Spearman; report p < 0.001; add paired-difference CIs and multiple-testing correction; unify or clearly separate Exp 1 vs Exp 3; state confidence units; add natural-code-switching and generation-metric follow-ups.