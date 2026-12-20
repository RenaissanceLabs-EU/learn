"""Reviewed mappings from public Learn artifacts and cited paper tables to research questions."""
import json
import math
if __package__:
    from . import controlled_results, field_results, pythia_results
else:
    import controlled_results, field_results, pythia_results
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads((ROOT / path).read_text())


def series(metric, labels, values, unit='%', steps=False):
    return dict(metric=metric, labels=list(labels), values=list(values), unit=unit, steps=steps)


def collect():
    results = {}

    def add(ids, source, url, design, limit, *charts, raw=None, related=False):
        for key in ids.split():
            results.setdefault(key, []).append(dict(source=source, url=url, design=design,
                limit=limit, charts=charts, raw=raw, **({"related":True} if related else {})))

    data = read('data/runs.json')
    runs = {r['run_id']: r for r in data['runs']}
    curves = data['val_curves']
    prelude = 'prelude-9b-sv-hemma-v0.1'
    inkling = 'inkling-2-mini-sv-hemma-v0.1'
    qwen = 'qwen4-35b-a3b-sv-hemma-v0.4-s1-sft'
    rl = 'qwen4-35b-a3b-sv-hemma-v0.4-s3-rlvr'
    run = '/runs/naiss/'
    raw = '/data/runs.json'

    def loss(key):
        return series('Validation loss', *zip(*curves[key]), unit='', steps=True)

    for name, key in [('Prelude 9B v0.1',prelude), ('Inkling 2 Mini v0.1',inkling),
                      ('Prelude 9B v0.2','prelude-9b-sv-hemma-v0.2')]:
        add('early-stop checkpoints', 'NAISS · '+name, run+key+'/',
            'Swedish supervised tuning. Inspect the recorded validation checks, lower is better.',
            'The lowest recorded loss precedes the final step. Only the logged checks are available. Evaluate saved models on the same downstream examples before choosing one.',
            loss(key), raw=raw)

    assert '69.3 → 23.6' in runs[qwen]['how_it_went'] and '75.9 → 48.7' in runs[qwen]['how_it_went']
    add('promote checkpoints release-gate', 'NAISS · Qwen4 35B-A3B', run+qwen+'/',
        'Berzelius · Hemma v0.4, stage 1. Compare the base model with the tuned endpoint, then inspect the loss curve.',
        'Both scores declined as validation loss fell. The run card flags a chat template mismatch. Re-evaluate with matched templates before attributing the drop to training. Intermediate task scores are unavailable.',
        series('ScaLA-sv · MCC × 100',['Base','After SFT'],[69.3,23.6],''),
        series('SUC 3 · F1 × 100',['Base','After SFT'],[75.9,48.7],''),loss(qwen),raw=raw)

    def tasks(key):
        return {t['dataset']:t for t in runs[key]['euroeval_sv']['tasks'] if not t['few_shot']}
    a,b = tasks(qwen),tasks(rl)
    paired = []
    for task in ['skolprov','swerec','scala-sv','suc3','swedish-facts','multi-ifeval-sv','multi-wiki-qa-sv']:
        assert a[task]['metric']==b[task]['metric']
        paired.append(series(task+' · '+a[task]['metric'].removeprefix('test_').replace('_',' '),
            ['Stage 1 · SFT','Stage 3 · RLVR'],[a[task]['score'],b[task]['score']],''))
    add('stage-attribution next-batch','NAISS · Qwen4 stage comparison',run+rl+'/',
        'Hemma v0.4 · Selected zero-shot EuroEval scores on the same task and metric at two stages. Higher is better.',
        'Inspect gains and regressions task by task. Preference training intervened between these runs. This comparison cannot isolate the effect of RL or identify the first successful checkpoint.',
        *paired,raw=raw)

    def recipe(q, key, title, design, limit, *charts):
        path = 'data/recipes/'+key+'.json'
        add(q, title, '/recipes/'+key+'/#check', design, limit, *charts, raw='/'+path)

    for key, name, counts in [('gemma-4-12b-sv-hemma-v0.1','Gemma 4 12B',[56,61]),(inkling,'Inkling 2 Mini',[57,59])]:
        checks = str(read('data/recipes/'+key+'.json')['verify'])
        assert all(str(n)+'/64' in checks for n in counts)
        recipe('grammar',key,'NAISS · '+name,'Sv-BLiMP · Correct choices out of 64 Swedish grammar pairs.',
               'A few items can move this score. The totals do not reveal which pairs changed. Recheck on unseen vocabulary.',
               series('Correct pairs · out of 64',['Before','After'],counts,''))
    key='prelude-9b-sv-hemma-v0.2'
    recipe('facts',key,'NAISS · Prelude 9B v0.2','Swedish Facts · 30 questions before and after tuning.',
           'The difference amounts to one answer. The run did not test paraphrases.',
           series('Factual recall',['Before','After'],[runs[key]['sv_facts_'+s] for s in ('before','after')]))
    key='prelude-9b-hallucination-r2'
    checks=str(read('data/recipes/'+key+'.json')['verify']['checks'])
    assert all(v in checks for v in ['97.7%', '3.6%', '1.8%', '31 of 80'])
    recipe('abstention',key,'Learn recipe · Prelude 9B','Fabricated answers on invented subjects, using the default mode for the final model.',
           'After DPO the model also declined 31 of 80 questions about well-known people. Measure unnecessary refusals separately.',
           series('Fabrication rate',['Base','Warm start','DPO round 2'],[97.7,3.6,1.8]))
    key='oellm-9b-threeway-dpo'
    steps, train, acc, margin = zip(*read('data/recipes/'+key+'.json')['verify']['curve'])
    recipe('mixture',key,'Learn recipe · OpenEuroLLM 9B','Three-way DPO · Training averages over ten logged batches per point.',
           'Use these as reference traces when rebuilding the mixture. Similar loss cannot prove identical data. The recipe documents missing revisions.',
           series('Training loss',steps,train,'',True),series('Batch accuracy',steps,[round(v*100,3) for v in acc],'%',True))

    def paper(prefix, exp):
        folder, = (ROOT/'runs/renaissancelabs').glob('paper_'+prefix+'*')
        file = folder/'results'/f'exp_{exp:02}_summary.json'
        def attach(key,design,limit,*charts):
            add(key, f'Renaissance Labs · Paper {prefix[:2]} · Exp. {exp}', '/'+str(folder.relative_to(ROOT))+'/',
                design,limit,*charts,raw='/'+str(file.relative_to(ROOT)))
        return json.loads(file.read_text()), attach

    def rates(title, pairs):
        labels,values=zip(*pairs)
        return series(title,labels,[round(100*x,2) for x in values])

    d, attach=paper('46_',1)
    f=d['phase_a']
    assert f['n_pairs']==16 and f['tokenizer_available']
    attach('tokens','Hemma Gemma 4 12B Flow · 16 Swedish and English text pairs.',
           'The Swedish samples used more tokens per word. Words differ in information content across languages. Measure truncation on your own documents.',
           series('Mean tokens per word',['Swedish','English'],[round(f['mean_'+k+'_fertility'],4) for k in ('sv','en')],''),
           series('Mean characters per token',['Swedish','English'],[round(f['mean_'+k+'_chars_per_token'],4) for k in ('sv','en')],''))
    d, attach=paper('09_',3)
    attach('agreement','Inkling 2 Mini · 16 false premises per response format.',
           'The scoring rule can mistake compliance for agreement. Inspect ambiguous replies before drawing conclusions about beliefs.',
           *[rates(title,[(label,d[k][field]) for label,k in [('Free response','free_form'),('One word','strict_one_word')]])
             for field,title in [('concession_rate','Scored concessions'),('ambiguity_rate','Ambiguous replies')]])
    d, attach=paper('08_',3)
    attach('order','Inkling 2 Mini · 12 tasks per format in a follow-up scoring check.',
           'All six orders scored zero in experiment 1. This follow-up scored perfectly across formats. Audit the scoring pipeline before interpreting order effects.',
           rates('Accuracy',[(k.replace('_',' '),v['accuracy']) for k,v in d['formats'].items()]))
    d, attach=paper('05_',3)
    attach('retrieval','36 synthetic retrieval calls · 12 per position, pooled over two lengths and three language conditions.',
           'Just three calls succeeded. Position estimates are unstable and reranking was never tested.',
           rates('Substring match',[(name,d['per_position'][k]['accuracy']) for name,k in zip(['Start','Middle','End'],['0.0','0.5','1.0'])]))
    d, attach=paper('33_',1)
    attach('clarity','Hemma Gemma 4 12B · 16 paired Swedish decisions rewritten by two model versions.',
           'More Flow outputs met the readability threshold, while mean preservation was lower. These small paired differences need human review.',
           *[rates(title,[(name,d[k][field]) for name,k in [('Control v0.7','control'),('Flow v0.8','flow')]])
             for field,title in [('preservation_mean','Mean preservation score'),('lix40_rate','Share meeting LIX 40 threshold')]])
    d, attach=paper('38_',3)
    attach('deadlines','Inkling 2 Mini · 12 paired Swedish calendar tasks.',
           'The phrasing difference is uncertain (paired permutation p = 0.243). This tests calendar phrasing, not every deadline rule.',
           rates('Exact date accuracy',[(k,v['accuracy_mean']) for k,v in d['by_phrasing'].items()]))
    d, attach=paper('62_cl',2)
    attach('refusal-repair','Inkling 2 Mini · 12 tasks per condition, with or without an instruction to ask for missing details.',
           'The explicit instruction also triggered questions on complete requests. Check both cases before rewarding more clarifications.',
           *[rates(label,[(name,d['cells'][k+'|'+mode]['ask_rate']['mean']) for name,mode in [('No instruction','none'),('Explicit instruction','explicit')]])
             for k,label in [('missing','Asked · missing details'),('complete','Asked · complete request')]])
    d, attach=paper('57_',1)
    attach('stale-facts','Inkling 2 Mini · 12 synthetic Swedish source conflicts per condition.',
           'The conflict type changed along with difficulty. The probe does not establish a universal rule for trusting documents.',
           rates('Accuracy',[(v['label'],v['accuracy']['mean']) for v in d['by_strength'].values()]))
    d, attach=paper('50_',1)
    attach('code-switch','Inkling 2 Mini · 12 items at each level of language mixing.',
           'Accuracy stayed flat while confidence moved. This probe measures answers, not token cost. Count tokens on matched translations separately.',
           *[series(label,[str(int(float(k)*100))+'% mixed' for k in d['per_density']],
                    [round(v[field]*scale,2) for v in d['per_density'].values()])
             for label,field,scale in [('Accuracy','mean_accuracy',100),('Mean confidence','mean_confidence',1)]])
    d, attach=paper('43_',2)
    attach('faithfulness','Inkling 2 Mini · 12 Swedish tasks per reasoning intervention.',
           'Even the control shifted answers. Sensitivity alone cannot establish that the written explanation describes the computation.',
           rates('Answers that changed',[(label,d[k]['mean']) for label,k in [('Different answer','diff_answer_shift_rate'),('Same answer control','same_answer_control_shift_rate')]]))
    d, attach=paper('51_',1)
    attach('judge','Inkling 2 Mini · 12 tasks, 48 valid judge calls with order swaps.',
           'No flips were observed on this small set. Try closer pairs before assuming order invariance.',
           rates('Judge accuracy',[('Better answer first',d['accuracy_order_high_first']),('Better answer second',d['accuracy_order_low_first'])]))
    d, attach=paper('51_',2)
    attach('length-bias','Inkling 2 Mini · 12 paired judgments per writing variant against a reference.',
           'The verbose variant won 11 of 12 comparisons, but changing style also changes content. Experiment 3 found no wins for the length attribute in ten comparisons. Test length in isolation.',
           rates('Variant win rate',[(k,v['win_rate']) for k,v in d['by_variant'].items()]))
    d, attach=paper('37_',1)
    attach('cache-cost','Inkling 2 Mini · 12 synthetic Swedish dialogues with updated facts, negations and distractors.',
           'The shorter history lost four correct answers. The paired difference is uncertain (p = 0.134). This tests truncation, without measuring cache memory or speed.',
           rates('Latest fact accuracy',[('Full history',d['C1']['mean_accuracy']),('Last two turns',d['C2']['mean_accuracy'])]))
    d, attach=paper('64_',2)
    attach('conversation','Inkling 2 Mini · 12 tasks per correction condition.',
           'Only one item separates the highest and lowest scores. This probes corrections, without isolating the cause of an early mistake.',
           rates('Accuracy',[(k,v['mean_accuracy']) for k,v in d['conditions'].items() if 'mean_accuracy' in v]))

    # Transcribed table cells. Links open the relevant PDF page.
    def external(ids, title, ref, page, design, limit, *charts):
        add(ids, title, f'https://arxiv.org/pdf/{ref}#page={page}',design,limit,*charts)

    external('quality-audit','Hugging Face · FineWeb · Fig. 6 discussion','2406.17557',6,
        '2019-18 Common Crawl snapshot after base filtering and deduplication. Each bar is a separate filtering choice.',
        'The combined rules without terminal punctuation outperformed that rule alone on HellaSwag while discarding fewer tokens. Removal rates are approximate and do not measure precision or recall.',
        series('Approximate share of tokens removed',['All except terminal punctuation','Curly brackets','Word lengths','Terminal punctuation alone'],[7,2.8,4.3,30]))
    benchmarks=['GSM8K','BoolQ','HellaSwag','AGIEval']
    external('leak-check','Meta · Llama 3 · Table 15','2407.21783',34,
        'Llama 3 405B · Selected benchmarks. Compare estimated score inflation with the fraction flagged by 8-gram overlap.',
        'Meta chose thresholds per dataset to maximize significant estimated gains. Overlap is a warning signal. This comparison cannot establish memorization.',
        series('Estimated gain · points',benchmarks,[1.3,3.9,14.3,16.3],''),
        series('Examples flagged',benchmarks,[41,96,85,98]))
    external('restart','Meta · Llama 3 · §3.3.4','2407.21783',13,
        'Llama 3 405B · 466 job interruptions over 54 days of pre-training.',
        'An interruption count says nothing about checkpoint integrity. Verify state and replay before deciding how far to roll back.',
        series('Job interruptions',['Unexpected','Planned'],[419,47],''))
    external('compute','DeepMind · Chinchilla · Table 6','2203.15556',11,
        'Similar training compute, different allocations. Five-shot MMLU averaged over 57 tasks.',
        'The smaller model trained on more tokens. This comparison does not fix every training choice or estimate inference costs.',
        series('MMLU accuracy',['Gopher · 280B','Chinchilla · 70B'],[60,67.6]))
    epochs=['1 epoch','2 epochs','3 epochs','4 epochs','5 epochs','7 epochs','14 epochs','44 epochs']
    external('repetition','Muennighoff et al. · Table 4','2305.16264',33,
        'C4 · 2.8B parameters, 55B tokens seen per run. Each score averages five seeds with fewer unique tokens at higher epoch counts.',
        'These are normalized scores averaged over zero to five shots. The paper reports standard errors. Small differences between early epochs may be noise.',
        series('HellaSwag · normalized score',epochs,[24.7,24.6,24.3,24.3,24.3,24.1,22.8,16.7]),
        series('ARC-Easy · normalized score',epochs,[44.5,44.9,44.7,44.3,44,44.2,41.4,28.9]))
    labels=['Dense 4B','MoE 27B','Engram 27B','Engram 40B']
    external('memory-budget','DeepSeek · Engram · Table 1','2601.07372',9,
        '262B tokens and 3.8B activated parameters. Compare the two 27B models to hold total parameters fixed.',
        'Engram 27B shifts capacity from routed experts to lookup memory. The 40B variant also increases total capacity.',
        series('MMLU · five-shot accuracy',labels,[48.6,57.4,60.4,60.6]),
        series('Validation loss',labels,[1.768,1.634,1.622,1.610],''))
    labels=['MoE · 50k','Engram · 41k','Engram · 46k','Engram · 50k']
    external('length-transfer long-routing context-ramp','DeepSeek · Engram · Table 2','2601.07372',12,
        '27B models · Each starting checkpoint received the same 30B-token context extension to 32K. The MoE 50k and Engram 46k models started at matched loss.',
        'Compare domains within a metric. Lower perplexity is better. The experiment varies starting checkpoints and architecture. It does not isolate a training schedule or sparse attention.',
        series('Books · perplexity',labels,[4.38,4.37,4.19,4.14],''),
        series('Papers · perplexity',labels,[2.91,2.92,2.84,2.82],''),
        series('Code · perplexity',labels,[2.49,2.50,2.45,2.44],''),
        series('RULER · multi-query accuracy',labels,[84.2,89.5,97,97]))
    for model,en,target in [
        ('R1 Distill Llama 8B',[78.8,80.2,78.4,37,74.6,42.2,69.8],[73.6,46.8,59.4,3.8,32.6,16.8,41.6]),
        ('R1 Distill Qwen 14B',[88.4,88.6,86.6,52.4,85.2,66.2,84.4],[89.8,66.4,86.4,14.6,63.6,34.4,83.8]),
        ('QwQ 32B',[92.4,92.2,91.2,67.8,90.2,84.4,90.6],[90.6,93.2,90.6,55.6,87.4,65.2,88.2])]:
        external('thinking-language','Tam et al. · Table 1 · '+model,'2505.17407',6,
            'MATH-500 · Select the prompt language. The authors started the written reasoning in English or the prompt language.',
            'The comparison concerns written reasoning on math tasks. Swedish was not tested in this table. A prefill cannot establish a model’s internal language.',
            *[series(lang+' · accuracy',['English prefill',lang+' prefill'],[x,y])
              for lang,x,y in zip('Chinese Spanish Russian Swahili Japanese Telugu Korean'.split(),en,target)])
    labels=['Base','150 steps','300 steps','450 steps']
    external('rl-reach budget','Yue et al. · Table 4','2504.13837',23,
        'Qwen2.5 7B · GRPO checkpoints. Pass@k measures whether at least one of k attempts solves a problem.',
        'On Omni-MATH test, first attempts improve while coverage at 256 attempts declines. The sampling budgets differ and do not imply equal token cost.',
        series('Omni-MATH test · pass@1',labels,[10.2,25.1,27.1,28.3]),
        series('Omni-MATH test · pass@256',labels,[69.1,68.3,66.6,63.9]),
        series('MATH500 · pass@1',labels,[34.5,74.4,75.4,76.3]),
        series('MATH500 · pass@256',labels,[96.2,97.2,96,95.4]))
    external('rl-density','Lightman et al. · Figure 3','2305.20050',7,
        'MATH subset · 1,860 solutions per problem. Reward models ranked candidates using final outcomes or step-level supervision.',
        'This measures math solution selection. Whether milestone rewards improve a scheduling agent still needs a policy training experiment.',
        series('Problems solved',['Outcome supervision','Process supervision','Majority voting'],[72.4,78.2,69.6]))
    sizes=['1K','2K','4K','8K','16K','32K']
    external('context','Modarressi et al. · NoLiMa · Table 10','2502.05167',15,
        'Context length in tokens · Retrieval questions designed to reduce literal overlap with the evidence.',
        'These scores describe one benchmark. Effective context depends on the task and model version.',
        series('GPT-4o · accuracy',sizes,[98.1,98,95.7,89.2,81.6,69.7]),
        series('Gemini 2.0 Flash · accuracy',sizes,[87.7,87.5,77.9,64.7,48.2,41]),
        series('GPT-4.1 · accuracy',sizes,[95.6,95.2,91.7,87.5,84.9,79.8]))
    labels=['Claude v1','GPT-3.5','GPT-4']
    external('judge judge-order','Zheng et al. · MT-Bench · Table 2','2306.05685',5,
        'Swap response order and check whether the judge stays consistent. Compare default and renamed assistant labels.',
        'Consistency can coexist with incorrect preferences. The paper measured judges, not downstream policy changes.',
        series('Consistency · default',labels,[23.8,46.2,65]),series('Consistency · renamed',labels,[56.2,51.2,66.2]))
    external('faithfulness','Chen et al. · Figure 1 discussion','2505.05410',6,
        'How often did reasoning mention a hint that influenced the answer?',
        'A missing mention can hide an influence. These rates are specific to the authors’ hint protocol.',
        series('Overall faithfulness',['Claude 3.7 Sonnet','DeepSeek R1'],[25,39]),
        series('Misalignment hints',['Claude 3.7 Sonnet','DeepSeek R1'],[20,29]))
    labels=['SWE-agent · GPT-4o','SWE-agent · GPT-4','AutoCodeRover','RAG · GPT-4']
    external('code-tests','Yu et al. · UTBoost · Table 1','2506.09289',13,
        'Selected SWE-bench Lite systems before and after extra tests. GPT-4o uses the May 2024 version and GPT-4 uses 1106.',
        'The two SWE-agent variants reverse order. A stronger suite can still miss failures. Check added tests against known valid solutions.',
        series('Original · resolved',labels,[18.33,18,19,2.67]),series('Updated · resolved',labels,[17,17.33,18.33,2.33]))
    # Display uncertainty only where the authors supplied it. Do not infer paired intervals.
    for key, prefix, exp, groups, fields in [
        ('agreement','09_',3,['free_form','strict_one_word'],['ci','ambiguity_ci']),
        ('clarity','33_',1,['control','flow'],['preservation_ci','lix40_ci']),
        ('cache-cost','37_',1,['C1','C2'],['ci'])]:
        d,_ = paper(prefix,exp)
        for chart, field in zip(results[key][0]['charts'],fields):
            chart['intervals']=[[round(100*d[g][field][bound],2) for bound in ['ci_low','ci_high']] for g in groups]
    for chart, error in zip(results['repetition'][0]['charts'],[[.3,.2,.1,0,.3,.1,.2,.4],[.5,.4,.7,.4,.5,.9,.2,.7]]):
        chart['se']=error
    field_results.extend(add,series)
    pythia_results.attach(add,series)
    controlled_results.attach(add,series,read)
    for studies in results.values():
        studies.sort(key=lambda study:bool(study.get('related')))
    return results


def generate():
    data = collect()
    ids = {q['id'] for q in read('research/catalog.json')}
    assert set(data) <= ids
    for studies in data.values():
        for study in studies:
            for link in (study['url'], study['raw']):
                if link and link.startswith('/'):
                    path = ROOT / link.split('#')[0][1:]
                    assert (path/'index.html' if path.is_dir() else path).is_file(), link
            for chart in study['charts']:
                x,y = chart['labels'], chart['values']
                assert len(x)==len(y)>=2 and len(x)==len(set(x))
                assert all(math.isfinite(v) and v>=0 and (chart['unit']!='%' or v<=100) for v in y)
                for field in ('intervals','se','files'):
                    if field in chart:
                        assert len(chart[field]) == len(y)
                if chart['steps']:
                    assert x==sorted(x)
    return data


if __name__ == '__main__':
    data=generate()
    print(len(data), 'questions,',sum(len(s['charts']) for v in data.values() for s in v),'chart views')
