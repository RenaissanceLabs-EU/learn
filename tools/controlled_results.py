"""Summarize measured Learn CPU runs. Build from checked-in observations only."""
from statistics import mean, median


def attach(add, series, read):
    lookup = read('data/research-lookup.json')
    add('lookup-edits','Learn · Character lookup test','/data/research_lookup.py',
        f"Delete one letter at every possible position in {lookup['words']:,} distinct English-alphabet words from Learn transcripts. Count the original distinct lookup keys still present, averaging first by word.",
        'Exact character sequences of length 2–5 stand in for memory keys. This measures key survival only. A model could recover the answer through other paths.',
        series('Keys retained',[k+' letters' for k in lookup['retention']],[round(v*100,2) for v in lookup['retention'].values()]),
        raw='/data/research-lookup.json',related=True)
    data = read('data/research-replay.json')['runs']
    assert len(data)==5 and all(r['replay']['uninterrupted']==r['replay']['restored'] for r in data)
    runs = [r['replay'] for r in data]
    src = '/data/research_replay.py'
    raw = '/data/research-replay.json'
    def replay(name,fn):
        return series(name,['Continuous','Exact resume','Reshuffled','Reset optimizer'],
                      [round(mean(fn(r[key]) for r in runs),5) for key in ('uninterrupted','restored','shuffled','missing_optimizer')],'')
    charts = [replay('Parameters changed vs continuous',lambda r:r['changed']),
              replay('Weight distance · L2',lambda r:r['distance']),
              replay('Inkling · loss in nats per byte',lambda r:r['loss'][0]),
              replay('Burnout · loss in nats per byte',lambda r:r['loss'][1])]
    for key,design in [
        ('resume-order','At step 64, save a byte-level GRU and AdamW. Restore and finish the same 64 batches in their original order or shuffled.'),
        ('checkpoint-health','Deliberately omit the optimizer state on resume. Compare against a full restore and an uninterrupted reference after another 64 updates.')]:
        add(key,'Learn · CPU restart test',src,design+' Means across five seeds on Learn transcripts.',
            'All 17,344 final parameters matched on exact resume. A plausible loss can hide a divergent trajectory. This checks missing state on one CPU, leaving shard corruption and distributed replay untested.',
            *charts,raw=raw)
    add('batch-shift','Learn · Batch and mixture sweep',src,
        'Train a byte-level GRU on 2,048 sequences from AI and psychology transcripts per run. Change the AI share and batch size. Each point averages five seeds. Lower loss is better.',
        'Matching sequences gives the larger batch fewer updates. Learning rate stays at 0.008. Each evaluation uses one held-out transcript, so compare within a task.',
        *[series(f'{label} · batch {size} · nats per byte',[f'{p}% AI' for p in (0,25,50,75,100)],
                 [round(mean(r['sweep'][size][i][j] for r in data),4) for i in range(5)],'')
          for j,label in enumerate(['Inkling','Burnout']) for size in ('8','32')],raw=raw)
    controls = read('data/research-controls.json')
    assert len(controls)==5
    assert all(len(r['saves'][p]['stalls'])==64//int(p) for r in controls for p in ('4','16','64'))
    src = '/data/research_controls.py'
    raw = '/data/research-controls.json'
    add('save-frequency','Learn · Blocking checkpoint test',src,
        'Run 64 more GRU updates after warmup. Change the interval between synchronous saves of weights, AdamW state and step. Each file is flushed and synced. Medians across five seeds.',
        'This tiny local CPU run measures blocking time. It excludes network storage and failure rates. More frequent saves reduce potential replay work.',
        *[series(label,['Every 4 steps','Every 16 steps','Every 64 steps'],
                 [round(1000*median(fn(r['saves'][p]) for r in controls),2) for p in ('4','16','64')],'')
          for label,fn in [('Time blocked on saves · ms',lambda x:sum(x['stalls'])),('Elapsed time · ms',lambda x:x['elapsed'])]],raw=raw)
    add('loss-spike','Learn · Controlled replay',src,
        'Restart a GRU after 96 updates. Reverse the bytes in just the second batch or raise the learning rate from 0.008 to 0.8 throughout. Inspect the next 16 training losses averaged over five seeds.',
        'Deliberate stress tests on Learn transcripts. A transient jump and persistent divergence are clues for replay, not universal restart thresholds.',
        *[series(label+' · nats per byte',range(97,113),[round(mean(r['stress'][i][j] for r in controls),4) for j in range(16)],'',True)
          for i,label in enumerate(['Normal','One reversed batch','High learning rate'])],raw=raw)
    add('forget-window','Learn · Spaced recall experiment',src,
        'Teach a byte-level GRU eight fictional station codes in eight supervised updates. Vary their spacing while keeping the final exposure and background text fixed. Check recall after more transcript training.',
        'Five seeds with eight codes each. Exact next-byte accuracy is coarse. Inspect target loss for smaller changes. The station codes are synthetic and the training measurements are real.',
        *[series(f'{label} · {gap} step spacing',['Immediate','+8 steps','+32 steps','+64 steps'],
                 [round(mean(r['memory'][i][j][field] for r in controls)*scale,4) for j in range(4)],unit)
          for field,label,scale,unit in [('correct','Exact recall',12.5,'%'),('loss','Target loss · nats',1,'')]
          for i,gap in enumerate((1,4,8))],raw=raw)
    directory = read('data/research-directory.json')
    src = '/data/research_directory.py'
    raw = '/data/research-directory.json'
    add('fact-update','Learn · Dated memory test',src,
        'Teach a byte GRU eight fictional 2024 station codes, then change every code in 2025. Train 120 more updates on the new entries alone or alternate dated versions at equal examples per station.',
        'Five seeds, eight stations each. Both versions use explicit years. This tests recall of a tiny directory without generalization to natural questions.',
        *[series(label,['Before update','Current only','Both years'],
                 [100*sum(r[arm][i] for r in directory['directory'])/40 for arm in ('baseline','current','history')])
          for i,label in enumerate(['2024 code accuracy','2025 code accuracy'])],raw=raw)
    assert len(directory['directory'])==5
    test = [r for r in directory['runs'] if r['seed']>=5]
    assert len(test)==30
    counts = [[sum((max(r['losses'][1:])>2*r['losses'][0])==label and
                   (r['relative_step']>=directory['cutoff'])==flag for r in test)
               for flag in (True,False)] for label in (True,False)]
    assert counts==directory['counts']
    (tp,fn),(fp,tn) = counts
    add('clip-trigger','Learn · Update size warning test',src,
        f"After 64 GRU updates, try six learning rates. Flag an update when its L2 size reaches {100*directory['cutoff']:.2f}% of the previous weight norm. Test whether loss exceeds twice its initial value within seven more steps.",
        'Fit on five seeds, evaluate on five new seeds at the same six rates. Branches share starting states within a seed. This threshold is specific to induced learning-rate shocks.',
        series('Spike followed · held-out branches',['Flagged','Unflagged'],[tp,fn],''),
        series('No spike followed · held-out branches',['Flagged','Unflagged'],[fp,tn],''),raw=raw)
