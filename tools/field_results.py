"""Reported comparisons, transcribed from the indicated PDF pages. One row per metric."""


def extend(add, series):
    def study(key, title, ref, page, setup, caveat, labels, *rows, related=False):
        charts = [series(name, labels.split('|'), values, unit[0] if unit else '%')
                  for name,values,*unit in rows]
        add(key, title, f'https://arxiv.org/pdf/{ref}#page={page}', setup, caveat, *charts, related=related)

    study('synthetic-data','Gerstgrasser et al. · Table 2','2404.01413',21,
          'Fourth training generation. Compare retaining the growing pool with replacing it by synthetic data. Lower cross-entropy is better.',
          'Growing the replacement set controls for size in the 9M experiment. Neither setup identifies an optimal percentage of human text.',
          'Accumulate|Replace',('GPT-2 9M · loss',[1.74,2.39],''),('Llama 2 126M · loss',[1.59,2.23],''))
    study('filter-proxy','DataComp-LM · Figure 3','2406.11794',5,
          'Ten curation methods. Compare performance at each smaller scale with a 7B run, using the paper’s 1× compute settings.',
          'Pearson correlation measures association across methods. A high correlation can still hide a swap between the top two corpora.',
          '400M|1B|3B',('Pearson correlation with 7B',[.838,.956,.982],''))
    study('dup-local','DataComp-LM · Table 17','2406.11794',61,
          '1B scale · Four separate deduplication choices on a 76B-token crawl. Inspect removal and benchmark scores together.',
          'The aggregate CORE score cannot show which regional exceptions were lost. Audit a regional holdout before adopting a filter.',
          'No deduplication|Exact|MinHash|Suffix array|Bloom filter',('Tokens removed',[0,13,18,33,26]),('CORE score',[24.7,26,25.6,26.6,26.8],''),related=True)
    add('tags','Renaissance Labs · Router paper · Limitations',
        'https://huggingface.co/RenaissanceLabsEU/one-model-router-v1/blob/main/paper/main.tex',
        'The authors counted 3,278,257 models in a Hugging Face Hub snapshot.',
        'These are metadata counts at collection time. Validate inferred labels against manually checked examples before indexing them.',
        series('Models by pipeline tag',['Tagged','Untagged'],[1151935,2126322],''),related=True)
    study('numeric-chunks','Tokenization Counts · Figure 4 discussion','2402.14903',3,
          'GPT-3.5 Turbo 0301 · Addition with standard left-to-right chunks or comma-separated groups aligned from the right.',
          'Commas change the input format too. Test the same operands with a controlled tokenizer before choosing a vocabulary.',
          'Left to right|Right to left',('One example · accuracy',[68.5,95.6]),('Eight examples · accuracy',[75.6,97.8]))
    study('byte-names','Meta · Byte Latent Transformer · Table 3','2412.09871',13,
          'Two 8B models trained on 1T tokens. CUTE tests operations on characters and words.',
          'Spelling and character substitution test component skills. Neither measures exact copying of unfamiliar names across scripts.',
          'Llama 3 BPE|BLT',('Spelling',[1.1,99.9]),('Character substitution',[.4,48.7]),('Word substitution',[16.4,72.8]),related=True)
    study('entropy-noise','Meta · Byte Latent Transformer · Table 3','2412.09871',13,
          'HellaSwag · 8B models trained on 1T tokens. Select an input perturbation to compare the reported scores.',
          'Noise lowered scores for both models. The experiment does not measure how many compute cycles went to the noisy spans.',
          'Llama 3 BPE|BLT',('Original',[79.1,80.6]),('Average under noise',[56.9,64.3]),('Random case',[55.3,65.7]),('Repeated characters',[57,66.6]),related=True)
    study('vocab-update','Teaching Old Tokenizers New Words · Table 1','2512.03989',6,
          'Llama 2 · Average relative gain in bytes per token over a separately trained extension across 70 languages.',
          'This compares extension methods at each size. Compression alone cannot determine when retraining the embeddings pays for itself.',
          '+1k|+2k|+4k|+8k|+16k|+32k',('Compression gain',[4.6,5.2,6.1,6.9,7.4,7.7]),related=True)
    study('expert-language','Understanding Multilingualism in MoEs · Table 3','2601.14050',7,
          'Qwen3 30B-A3B · Mask language-specific experts at different depths and measure output language consistency on FLORES-200.',
          'Late masking affected languages differently. Script and language were not independently varied.',
          'No mask|Early|Middle|Late',('Eight-language average',[90.9,92,90.6,56.9]),('French',[88,89.6,88.4,3.6]),('English',[98.8,99.2,99.6,98.8]))
    study('residual-width','DeepSeek · mHC · Table 4','2512.24880',13,
          '27B models · Compare a standard residual path with hyper-connections and their manifold-constrained variant. Both wider designs use expansion factor four.',
          'The two widened variants differ in their mixing constraints. These runs cannot establish the optimal width or memory budget.',
          'Baseline|HC|mHC',('GSM8K · exact match',[46.7,53.2,53.8]),('MATH · exact match',[22,26.4,26]),('MMLU · accuracy',[59,63,63.4]))
    study('checkpoint-health','Silent Data Corruption · Table I','2604.00726',9,
          'Controlled training faults in matrix multiplication. Compare mean evaluation loss across baseline, injected faults and recomputation. Lower is better.',
          'A degraded training state can still yield finite loss. This study injected compute faults, so it cannot diagnose a damaged checkpoint file.',
          'Baseline|Injected faults|Recomputation',('60M · 12 seeds',[3.50,3.61,3.50],''),('350M · 6 seeds',[3.25,3.37,3.25],''),('1.3B · 3 seeds',[3.26,3.34,3.26],''),related=True)
    study('loss-spike','ZClip · Table 2','2504.02507',8,
          '1B LLaMA pre-training · Inspect training loss at three learning rates under fixed or adaptive gradient clipping.',
          'Both methods diverged at the highest rate. The table shows final losses, not a batch replay. It cannot identify the cause of an individual spike.',
          '0.001|0.003|0.005',('Fixed threshold · training loss',[2.34,5.14,7.28],''),('ZClip · training loss',[2.18,2.14,5.91],''),related=True)
    study('clipping-cost','Moonshot AI · Kimi K2 · Appendix D','2507.20534',30,
          'QK-Clip at an attention logit threshold of 100. Count heads that triggered clipping at least once in the first 70,000 steps.',
          'The authors describe clipping becoming inactive later. The second share is the complement. This measures how many heads were affected, not the fraction of steps clipped or the time cost.',
          'Triggered|Never triggered',('Share of attention heads',[12.7,87.3]),related=True)
    study('multimodal-order','Moonshot AI · Kimi K2.5 · Table 1','2602.02276',3,
          'Vision begins at 0%, 50% or 80% of training. Vision shares during joint training rise from 10% to 20% to 50% to match total token budgets.',
          'The schedule and mix change together. Early fusion led on OCR, while text reasoning barely moved.',
          'Early|Middle|Late',('OCR',[65.7,64.1,61.5],''),('Vision reasoning',[43.8,40.7,39],''),('Text reasoning',[58.5,58.6,57.8],''))
    study('packing','Document Packing · Table 4','2512.14427',8,
          'Multi-hop questions · Compare refreshing document groups each epoch with reusing the same groups or only reshuffling their order.',
          'Fixed packing raised the reported hallucination rate in these tasks. The design did not separately change the attention mask.',
          'Unpacked|Repack each epoch|Fixed groups|Shuffle within groups',
          ('HotpotQA · hallucination rate',[15.52,11.09,32.91,14.88]),('HotpotQA · accuracy',[58.64,63.74,56.95,61.18]),
          ('2Wiki · hallucination rate',[9.15,2.03,12.6,3.76]),('2Wiki · accuracy',[69.84,75.06,69.61,73.24]))
    study('domain-replay','Continual pre-training · Table 3','2403.08763',16,
          '405M parameters · Start with 300B Pile tokens and continue on a German stream. Compare English retention with German adaptation.',
          'Replay recovered much of the English performance, with a small difference on German HellaSwag. Two replay fractions cannot establish an optimum.',
          'Before continuation|No replay|25% replay',('English evaluation accuracy',[33.95,29.2,32.48]),('German HellaSwag',[27.09,31.23,31.04]),
          ('Pile loss',[2.17,3.56,2.33],''),('German loss',[2.7,1.11,1.16],''))
    study('cooldown','Continual pre-training · Table 3','2403.08763',16,
          '405M models · Resume from 300B Pile tokens for 300B more on SlimPajama using a learning-rate rewarm, or train jointly on both corpora.',
          'With 5% replay, mean loss approached joint training. This comparison combines replay and schedule choices. It does not isolate the effect of the rewarm.',
          'Resume|Resume + 5% replay|Joint training',('Average validation loss',[2.47,2.37,2.35],''),('Pile loss',[2.44,2.23,2.17],''),('SlimPajama loss',[2.5,2.51,2.53],''))
    study('forget-window','Continual Memorization of Factoids · Table 1','2411.07175',5,
          'Each first-stage dataset was learned to 100% accuracy. Measure retained accuracy after a second stage on another dataset.',
          'The second dataset changed retention. This does not measure a safe interval between revisits.',
          'Before|After LAMA|After WebQA|After MATH',('PopQA retained',[100,7.7,72.5,92.4]),('TriviaQA retained',[100,4.3,68.6,87.6]),related=True)
    study('math-bridge','Ai2 · Olmo 3 · Table 10','2512.13961',29,
          'OlmoBaseEval · Round 3 mid-training mix with and without thinking traces and instruction examples.',
          'The full mixture raised math scores. Removing both data types together prevents attributing the difference to worked solutions alone.',
          'Neither data type|Full mix',('Math',[43.1,48.7],''),('Code',[23.3,24.4],''),('Average',[48.8,50.7],''))
    study('diversity','Only-IF · Table 3','2410.04717',11,
          'Start with 20k UltraInteract examples. Add 20k examples from one source or split the addition equally across two.',
          'Source, difficulty and style vary together. Compare these mixtures at fixed example count before treating diversity as the explanation.',
          'UltraInteract|OpenOrca|Alpaca|UltraInteract + OpenOrca|UltraInteract + Alpaca',
          ('Reported average score',[41.01,46.87,44.41,47.59,43.47],''))
    study('distill-length','Distilling the Essence · Table 4','2512.21002',7,
          '32B teacher to 4B student · Keep the first half of each training example. Scores are relative to the full-length training result.',
          'The retained fraction varies by dataset and test year. These percentages are performance retention, not absolute accuracy.',
          'OpenThoughts|Bespoke|Synthetic-1|Nemotron|SkyT1',('AIME 2024 · retained',[96.21,97.98,79.28,96.56,87.41]),('AIME 2025 · retained',[97.40,93.28,91.77,90.71,89.65]))
    study('mode-choice','Qwen · Qwen3 · Table 26','2505.09388',25,
          'Qwen3 8B · Compare thinking and direct response modes on Portuguese benchmarks.',
          'Reasoning gains vary by task. The study does not measure a learned routing rule or compare latency at equal cost.',
          'Direct|Thinking',('MT-AIME24',[20,56.7],''),('MMMLU',[72.9,78.6],''),('Multi-IF',[71.9,73.9],''))
    study('pair-distance','Meta · Llama 2 · Table 8','2307.09288',12,
          'Human preference strength, from clear decisions to nearly tied pairs. Each reward model is evaluated on its own test domain.',
          'Lower agreement on close pairs does not establish that training should discard them.',
          'Significantly better|Better|Slightly better|Negligible or unsure',('Helpfulness accuracy',[80.7,67.5,60.9,54.7]),('Safety accuracy',[94.3,76.3,65.7,55.3]))
    study('ties','DPO with ties · Table 2','2409.17431',8,
          'Qwen2.5 3B Instruct · One epoch of preference tuning. Compare standard DPO on clear pairs with two tie-aware losses trained on clear and tied pairs.',
          'The ordering changes with the regularization parameter β. Both the loss and the training pairs differ.',
          'DPO|DPO-RK|DPO-D',('GSM8K exact match · β 0.1',[76.4,83.5,81.7]),('GSM8K · β 0.3',[83.7,84.4,83.2]),('GSM8K · β 0.5',[83.6,83.8,84.5]),('GSM8K · β 1',[83.5,84.1,83.7]))
    study('reference-age','Liu et al. · Reference Policies · Table 5','2407.13709',8,
          'Best length-controlled AlpacaEval 2 scores over β for two starting policies. Self uses the supervised checkpoint as reference.',
          'The best reference differed by starting model. This compares reference identity rather than checkpoint age alone.',
          'Self|Mistral Instruct v0.2|Llama 3 70B Instruct',('Mistral 7B',[16.25,20.25,15.37],''),('Tulu 2 7B',[10.46,7.85,11.17],''))
    study('checker-gap','TinyV · Table 1','2505.14625',9,
          'Qwen2.5 7B · Final math accuracy after training with three different answer checkers.',
          'TinyV led on HardVerify-Math but trailed Prime on AMC. Benchmark-specific differences can be hidden by a mean.',
          'Prime Verifier|DeepScaleR|TinyV',('HardVerify-Math',[58.64,53.01,68.68]),('AMC',[44.58,38.55,43.37]),('Average',[51.82,49.18,54.46]))
    study('self-repair','Fission-GRPO · Table 2','2601.15625',8,
          'Qwen3 8B · Multi-turn tool use on BFCL v4 after ordinary GRPO, generic error feedback or dynamically simulated failures.',
          'This is recovery training with RL. It motivates testing failed tool calls as supervised demonstrations separately.',
          'GRPO|Static feedback|Dynamic feedback',('Overall accuracy',[42.75,44,46.75]),related=True)
    study('sim-transfer','ToolBench-X · Table 2','2606.25819',5,
          'Controlled tool failures · Compare final task success by exception type. Original fractions are converted to percentages.',
          'These tests expose uneven robustness across simulated failure modes. Production transfer needs a separate live evaluation.',
          'Execution|Invocation|Output|Specification',('GPT-4o',[29.1,24.9,52.7,41.8]),('Claude Sonnet 4.6',[33.2,27.2,65.5,45.4]),related=True)
    study('delegation','Moonshot AI · Kimi K2.5 · Table 6','2602.02276',14,
          'Agentic search · Compare Kimi K2.5 alone with its Agent Swarm configuration.',
          'The systems may spend different amounts of compute. The results do not isolate which requests should be delegated.',
          'Single agent|Agent Swarm',('BrowseComp',[60.6,78.4],''),('WideSearch',[72.7,79],''))
    study('tool-switch','Ai2 · Olmo 3 · Table 31','2512.13961',62,
          'Olmo 3 Instruct 7B · LitQA2 uses scientific corpus tools. SimpleQA uses search and browsing.',
          'Tool access helped both tasks by different amounts. Compare latency and failure rates before routing every request.',
          'Without tools|With tools',('LitQA2',[24.4,38.2],''),('SimpleQA',[3.3,79.2],''))
    study('image-budget raw-resolution','Google DeepMind · Gemma 4 · Tables 6 and 12','2607.02770',6,
          'Gemma 4 12B in thinking mode. Compare the same benchmark at two visual token budgets. The lower-budget table is on page 17.',
          'InfographicVQA benefited more than MMMU Pro. Resolution changes cannot isolate encoder design or identify which regions should get more tokens.',
          '280 vision tokens|1,120 vision tokens',('InfographicVQA',[58.7,88.4],''),('MATH-Vision',[76.7,79.7],''),('MMMU Pro',[67.7,69.1],''),related=True)
    study('clip-trigger','AWS · HLAT 70B · Figure 2','2404.10630',5,
          'Gradient spike events by duration. The team compared the norm against a running average over 20 steps.',
          '797 of 922 events resolved in one step. These counts describe persistence, without establishing how well a threshold predicts divergence.',
          '1 step|2 steps|3 steps|4 steps|5 steps|6 steps|7 steps',('Spike count',[797,89,25,7,2,1,1],''),related=True)
    study('filter-dialects','Dodge et al. · C4 · §5','2104.08758',7,
          'Estimated exclusion rates under the C4 blocklist. Categories are document-level dialect classifier assignments.',
          'The disparity warrants a manual audit. Classifier labels cannot identify the writer or tell us how much useful content was lost.',
          'White-aligned English|Other English|Hispanic-aligned English|African American English',('Documents excluded',[6.2,7.2,32,42]))
    study('audio-sync','AV-SyncBench · Table 2','2607.00726',3,
          'Global audio offsets · 15,000 samples across 1,500 videos. Values are percentages converted from the reported fractions.',
          'Larger offsets were easier for Synchformer to detect. This measures synchronization detection, not downstream visual grounding.',
          '50 ms|100 ms|200 ms|300 ms|500 ms',('Synchformer · accuracy',[51,54.1,58.2,62.2,66.2]),('SparseSync · accuracy',[51.8,51.4,56.1,60.2,64.8]),related=True)
    study('hybrid-layers','NLL-guided layer selection · Table 1','2606.27791',5,
          'Qwen3 4B Thinking · LongMemEval 24k, 500 samples. Keep full attention in nine of 36 layers and vary their placement.',
          'The selected layers matter even at the same budget. The paper estimates roughly four percentage points of uncertainty either side of each score.',
          'Periodic|LightTransfer|NLL-guided',('Accuracy · nine full layers',[54.2,38.2,64.6]))
    study('expert-bursts','Data and learning-rate schedules · Table 13','2610.29348',52,
          'MoE continuation · Average imbalance across 12 layers on two validation domains, before and after the switch to FineMath. One indicates balance.',
          'Domain-specific imbalance changes with the checkpoint. Short-lived queue spikes require per-step telemetry that these validation averages cannot supply.',
          'Before switch|462 steps later|Final check',('FineMath · imbalance',[1.216,1.006,1.015],''),('DCLM · imbalance',[1.005,1.029,1.043],''),related=True)
    study('anneal-mix','Data and learning-rate schedules · Table 4','2610.29348',25,
          '630M dense model · Two-stage switch to FineMath. Compare constant learning rate with decay during mid-training. Both finish at 100% math data.',
          'Each view fixes the math token budget and final mix. Lower math loss is better. Check general-domain loss separately.',
          'Constant rate|Matched decay',('10% math budget · loss',[1.5420,1.5394],''),('25% math budget · loss',[1.4717,1.4475],''),('47.75% math budget · loss',[1.4217,1.3826],''))
    study('fact-update','TiC-LM · Table 3','2504.02107',8,
          '3B models · 440B tokens. Log perplexity relative to the July 2024 oracle on changed versus unchanged Wikipedia content, in distribution.',
          'Lower is better. This measures adaptation to changes in text. Verify individual updated facts and nearby unchanged facts in a separate recall test.',
          'Cyclic cosine|Cyclic inverse root|ScheduleFree|Half replay',('Changed text',[.026,.024,.025,.029],''),('Unchanged text',[.031,.024,.025,.027],''),related=True)
    study('merge-branches','MergeBench · Table 8','2505.10833',20,
          'Average normalized performance across five categories including code and math. Compare selected merging methods on two Llama 3.1 8B starting points.',
          'Scores are normalized against specialist performance. This comparison varies the starting checkpoint and does not test a shared final tuning phase.',
          'Model soup|TIES|Task arithmetic|Consensus TA',('Base · normalized score',[81.1,81.4,84.8,83.5],''),('Instruct · normalized score',[88.6,93.7,90,91.1],''),related=True)
    study('tools-docs','Context compression for tool use · Table 2','2407.02043',7,
          'Compress the whole tool context or selectively compress portions of it at a 16× ratio. Compare with the original context.',
          'Compression strategy mattered. Evaluating a compressed prompt is different from training on a short API signature.',
          'Original|Overall compression|Selective compression',('API-Bank · accuracy',[71.47,61.70,72.49]),('APIBench · accuracy',[88.24,85.71,89.13]),related=True)
    study('reward-drift','Meta · Llama 2 · Table 26','2307.09288',52,
          'Selected batches of human preference data, combining safety and helpfulness. Inspect how response length and dialogue depth changed.',
          'The data distribution shifted. To decide when to refresh the scorer, test a frozen reward model on fresh human judgments.',
          'Batch 1|Batch 5|Batch 10|Batch 14',('Average response tokens',[159.3,163.1,230.2,258.9],''),('Average turns per dialogue',[4.4,3.7,3.7,4.3],''),related=True)
    study('visual-reward','KAWHI · Table 2','2603.27375',7,
          'Qwen2.5-VL 7B Instruct · Compare the starting model, GRPO and GRPO with an additional visual signal.',
          'Chart scores rose, but the benchmark alone cannot rule out shortcut learning. Repeat with swapped labels and values.',
          'Starting model|GRPO|GRPO + KAWHI',('ChartQA',[87.4,88.3,89.1],''),('CharXiv reasoning',[42.1,44.3,46.4],''),('ChartQAPro',[41.9,43.7,45.3],''))
    study('stopping','Decide Early and Explain Later · Table 1','2604.22266',6,
          'Multiple-choice tasks · Fraction of reasoning tokens after the last detected answer change under two detection rules.',
          'This is a retrospective measure. A deployed stopping rule would have to predict the final change without looking ahead.',
          'Qwen3 4B|Qwen3 8B|Qwen3 14B|Qwen3 30B-A3B',('Raw traces',[35.7,35.9,35.4,40.1]),('Denoised traces',[43.1,43.4,39.3,48.5]),related=True)
    study('trace-translate','Long Chain-of-Thought Across Languages · Table 2','2508.14828',8,
          'Qwen3 8B Base · Train on translated or distilled s1k examples. Evaluate MATH-500 with reasoning in the target language.',
          'Translation led on average across the nine non-English languages but not in every language. These are training choices, not translation of an already generated answer at inference.',
          'Distilled|Translated',('Non-English mean',[72.8,78.3]),('Chinese',[60,87.2]),('Thai',[83.8,81.6]),('Marathi',[76.2,70.8]),('Swahili',[57.8,64.4]))
    study('language-leak','Multilingual contamination report · Table 1','2410.16186',2,
          'Count of flagged models out of seven tested, derived by counting contamination marks for each benchmark.',
          'A flag applies to the dataset and model under this detection method. It cannot establish whether a specific translated item was memorized.',
          'XLSum|PAWS-X|XCOPA|XNLI|XQuAD|FLORES|XStoryCloze',('Flagged models out of seven',[5,6,6,7,7,7,7],''))

    study('paired-ratio','EleutherAI · Mallen & Belrose · Table 1','2410.13215',7,
          'Sequential supervised fine-tuning with weak labels priced at $0.10. At each budget, inspect the label mix with the best average accuracy across datasets and three seeds.',
          'These are best observed mixes at the paper’s prices. The authors compare buying weak and strong labels, leaving targeted relabeling open.',
          '$17|$65|$257|$1,025|$4,097',('Weak labels in best mix',[100,100,90,30,0]),('Mean accuracy',[60,70,77,82,87]),related=True)
    study('replay-errors','Aligning Language Models from User Interactions · Table 3','2603.12273',7,
          'Qwen3-8B before and after SDPO on two sources of user feedback. The WildChat run used 14,000 randomly sampled conversations.',
          'The training sets differ in content and selection. These averages cannot identify which individual corrections to keep.',
          'Original|WildFeedback|WildChat',('IFEval · prompt accuracy',[83.9,85,84.5]),('ArenaHard-v2 · hard prompts',[14,15.5,13.4]),
          ('AlpacaEval 2.0 · length-controlled win rate',[49.3,51.9,50.7]),('ArenaHard-v2 · creative writing',[13.7,16.2,14]),('MMLU-Pro · chain of thought',[62.5,63.3,62.4]),related=True)
    study('patch-stream','Dalirrooyfard & Ye · Table 3','2610.19139',46,
          'Median time to emit the first token over 30 runs with the same r50k encoding. Lower is faster.',
          'This measures the tokenizer alone. The wait for a safe boundary depends on the input and encoding.',
          'tiktoken|gigatoken|Online BPE',('English · ms',[10.95,10.86,.61],''),('Chinese · ms',[11.04,50.24,.77],''),('GitHub · ms',[10.91,10.70,.49],''))
    study('rollout-mix','Depth-Breadth Synergy in RLVR · Table 11','2508.13755',27,
          'Qwen2.5-Math-1.5B with DARS-HW. Both runs cap samples per prompt at 64 for 200 steps. One then lowers the cap linearly to 16.',
          'Check both metrics. A higher average single-attempt score came with fewer problems solved at least once in 128 tries. This preliminary comparison tests a schedule across prompts.',
          'Fixed at 64|64 → 16',('Pass@1 · average of 128',[50,50.9]),('Pass@128',[82.1,80.6]),related=True)
    study('parallel-check','Hossain et al. · Table 8','2609.22512',27,
          'Compare pairs of judges on the same preference decisions. A higher mean error correlation means their mistakes coincide more often than independence would predict.',
          'The same-provider frontier group contains Gemini pairs only. Differences between groups can reflect model ability as well as provider.',
          'Gemini pairs|Frontier across providers|Frontier + open|Both open',
          ('RewardBench · error correlation',[.40,.42,.07,.20],''),('PKU-SafeRLHF · error correlation',[.32,.42,.17,.29],''))
    study('cross-modal-judge','Zou et al. · Table 1','2604.17768',5,
          'Give the same visual judge the answer pair with and without the image. Compare how often its choice matches the benchmark.',
          'A judge can exploit clues in the wording. Agreement alone cannot establish whether the answering model used the image.',
          'Without image|With image',('MLLM-as-a-Judge · Llama 3.2 Vision 90B',[62.46,65.28]),('VL-RewardBench · Llama 3.2 Vision 90B',[55.44,59.46]),
          ('MLLM-as-a-Judge · LLaVA 1.6 34B',[59.96,58.95]),('VL-RewardBench · LLaVA 1.6 34B',[46.31,48.83]),related=True)
    study('monitor-shift','Haskins et al. · Table 2','2605.15257',17,
          'GPT-OSS-120B at epoch five in two branches of a synthetic document experiment. One branch learned about the monitor. Each evaluation used 100 trials.',
          'Detection is conditional on deception. Undetected deception uses all trials. This training intervention changes information about monitoring, leaving reward changes untested.',
          'Behavior only|Monitor aware',('Detection among deceptive trials',[82.6,43.5]),('Undetected deception across trials',[12,35]),('Deception across trials',[69,62]),related=True)
    study('tool-variety','GenTool · Table 2','2502.18990',7,
          'Compare fine-tuning with and without the extra task of ranking tools. The evaluation asks the model to select a tool and supply arguments.',
          'The ablation changes the training task. It does not isolate goal diversity from interface diversity.',
          'Without ranking|With ranking',('Llama 3.1 8B · tool selection',[83.68,90.15]),('Mistral 7B · tool selection',[69.39,80.28]),related=True)
    study('save-frequency','DataStates-LLM · Figures 11–12 and discussion','2406.10707',12,
          'The authors varied checkpoint frequency over 50 training iterations. Compare the reported lower bounds on checkpoint throughput speedup for DataStates-LLM over the alternatives.',
          'These are bounds across comparisons. To choose a save interval, measure blocking time on your own storage and estimate lost work between failures.',
          '7B model|13B model',('Minimum reported throughput speedup · ×',[3,4.2],''),related=True)

    study('filter-age','Time Waits for No One! · Table 2','2111.07408',6,
          'Temporal degradation scores for classifiers evaluated on text from other periods. Larger scores indicate faster deterioration.',
          'Periods vary by dataset. These are publisher, framing and review labels. To estimate a quality filter’s lifetime, repeat the test on human-rated web samples by crawl date.',
          'News publisher|Media framing|Yelp rating',('Temporal degradation · F1 points per period',[5.46,.98,.26],''),related=True)
    study('sound-patches','ReFrame · Table 2','2611.01835',7,
          'Moshiko on 1,225 recordings. Compare speculation during mutual silence, skipping work while listening, and enabling both. All changes are relative to dense inference.',
          'This changes decoding work in a speech model. It leaves the optimal number of input audio patches open.',
          'Mutual silence|Listening|Both',('GPU cost saved',[18.33,7.47,26.43]),('Frames with audio-codebook differences',[.518,.046,.552]),related=True)
    study('vision-retain','ViFT · Table 3','2502.11427',6,
          'Remove the text instruction component of ViFT while retaining caption training. Compare against the complete system on two visual tasks.',
          'Text instructions helped in this setup. Caption training and ability fusion are still present. The study does not track forgetting over a long text-only run.',
          'Without text instructions|Full ViFT',('MathVista',[43.9,49.2]),('LLaVA-Bench · score',[65.7,82.2],''),related=True)
    study('teacher-style','Subliminal Learning in Vision-Language Models · Table 1','2611.08538',8,
          'Qwen2.5-VL-3B students in the panda experiment. Compare similarity to the biased teacher across 1,200 panels after removing animal names and answer letters.',
          'Words can overlap even when choices differ. The paper reports paired differences from unrounded scores, so displayed values can differ by 0.01.',
          'Control student|Biased condition',('Token F1 · points',[4.92,8.14],''),('ROUGE-L · points',[20.75,23.1],''),('Jaccard · points',[3.14,5.26],''))
    study('local-style','Preferences for Idiomatic Language · Table 1','2602.03484',9,
          'Swedish minimal pairs before and after instruction tuning on translated data. The test rewards assigning higher likelihood to the more natural expression.',
          'Compare within a model. These tests measure sentence preference. A native-speaker study of generated answers would test register more directly.',
          'Before tuning|After tuning',('AI Sweden Llama · idioms',[94.14,88.91]),('AI Sweden Llama · filtered translationese',[82.08,59.7]),
          ('SmolLM continued · idioms',[81.79,68.41]),('SmolLM from scratch · idioms',[63.17,48.53]),related=True)
    study('panel-mix','M-RewardBench · Table 5','2410.15522',8,
          'Human agreement with the original benchmark preference before and after translation refinement, broken down by language.',
          'An agreement gap can reflect translation quality. The experiment does not pool these annotators into a majority vote.',
          'Hindi|Indonesian|Spanish',('Before refinement',[84.1,86.7,80]),('After refinement',[94.2,95.3,98]),related=True)
    study('task-order','Continually Learning LLMs · Table 8','2404.09339',18,
          'Advanced arithmetic benchmark with oracle tools. OPT-125M learns sequentially, either moving on entirely or replaying older examples. Means across ten seeds.',
          'Replay changes exposure to earlier tools. Final accuracy and forgetting measure retention here. Transfer to unseen tools needs a separate test.',
          'Sequential|With replay',('Final accuracy',[38.4,96.1]),('Forgetting · lower is better',[70.8,1]),('Learning accuracy',[95.1,92.8]),related=True)
    study('persona-drift','PERSIST · Table 2','2609.12373',9,
          'Compare drift in personalized dialogue under the PERSIST stress test. Lower scores indicate better preservation of the original persona.',
          'These scores summarize conversations. They cannot tell you the exact turn when a requested writing style disappears after a task switch.',
          'SFT|DPO|MemBank|RLPA|CORE',('Drift score',[18.6,16.4,13.8,12.6,10.1],''),related=True)
    study('audit-budget','Selective Annotation · Table 3','2405.12081',15,
          'Tagging task. Compare random selection, maximum entropy and SANT, which combines active learning with targeted expert review. Change the expert budget to see how overall annotation quality responds.',
          'These are benchmark labels with expert decisions represented by the reference labels. Testing free-form answers also requires measuring reviewer time and disagreement.',
          'Random|Max entropy|SANT',('30% budget · quality',[65.2,63.88,66.57]),('50% budget · quality',[74.79,74.24,77.63]),('70% budget · quality',[84.96,84.77,88.34]),related=True)
    study('image-budget','Semantic prominence-aware budgeting · Table 4','2603.14892',12,
          'LLaVA-1.5 7B keeps 64 visual tokens. Split them between salient regions and broader coverage using the benchmark average or an image-specific allocation.',
          'Adaptive allocation improves GQA here but slightly lowers TextVQA. The budget stays at 64 tokens throughout.',
          'Fixed split|Adaptive split',('GQA',[54.6,57.2]),('TextVQA',[55.4,55.3]),('POPE',[80.7,85.1]),('MMBench',[58.8,60.7]))
    study('rollout-mix','HeaPA · Table 4','2601.22448',18,
          'Qwen2.5-7B-Instruct with GRPO. Compare uniform prompt sampling, adaptive sampling and a difficulty curriculum against HeaPA, which adds new prompts.',
          'HeaPA changes both the sampler and the training pool. The fixed-pool arms isolate alternative ways of choosing prompts. A single next rollout can still go either way.',
          'Uniform|Reinforce-Ada|Curriculum|HeaPA + PathAgg',('DAPO-Math · Avg@16',[46.5,50.3,50.3,51.1]),('OpenR1-Math · Avg@16',[39.9,43.8,43.5,44]))
    study('self-repair','LeMa · Table 2','2310.20689',7,
          'Hold training volume at 5.8 million tokens. Compare correct worked solutions with training that includes mistakes and their corrections.',
          'Best saved checkpoint on GSM8K with greedy decoding. Selecting the best checkpoint may overstate gains. This tests mathematics rather than tool execution.',
          'Worked solutions|With corrections',('Llama 2 13B · accuracy',[64.2,65.7]),('Llama 2 70B · accuracy',[82.1,83.5]))
    study('stopping','LearnStop · Table 4','2606.30852',13,
          'Qwen3-8B with a learned early exit, averaged across 50 splits using a KV-cache fork. Compare accuracy with the fraction of total tokens saved.',
          'Both benchmarks lost accuracy. A mean can hide mistakes concentrated on the hardest items. Inspect those separately before deploying.',
          'Full reasoning|LearnStop',('MATH-500 · accuracy',[92.2,89.7]),('MATH-500 · tokens saved',[0,25.2]),('GSM8K · accuracy',[96,93.2]),('GSM8K · tokens saved',[0,45.7]))
