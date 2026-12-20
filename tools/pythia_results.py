"""Reproduce the checked-in EleutherAI checkpoint subset with the standard library."""
import json
from pathlib import Path
from urllib.request import urlopen

REVISION = 'a19eecb807ec2c79a39ebf18108816e6ffffc1d5'
BASE = f'EleutherAI/pythia/{REVISION}/evals/pythia-v1/'
SNAPSHOT = Path(__file__).resolve().parents[1] / 'data' / 'research-pythia.json'


def extract(fetch):
    out = []
    for multiple, folder, prefix in [(1,'pythia-160m/five-shot','160m-5shot'),(4,'pythia-160m-0.5MtokBS','160m-0.5MtokBS')]:
        for step in range(3000,144000,10000):
            step *= multiple
            path = f'{folder}/{prefix}_step{step}.json'
            data = fetch(path)
            assert data['config']['num_fewshot']==5
            assert data['config']['model_args'].endswith('revision=step'+str(step))
            row = dict(step=step, file=path)
            for task in ('piqa','arc_easy'):
                assert data['versions'][task]==0
                row[task] = data['results'][task]['acc']
            out.append(row)
    SNAPSHOT.write_text(json.dumps(dict(revision=REVISION, points=out),indent=2)+'\n')


def attach(add,series):
    data = json.loads(SNAPSHOT.read_text())
    assert data['revision']==REVISION
    url = 'https://github.com/EleutherAI/pythia/tree/'+REVISION+'/evals/pythia-v1/'
    def curve(points,task,name):
        return dict(series(name,[p['step'] for p in points],
                     [round(p[task]*100,2) for p in points],'%',True),
                     files=['https://raw.githubusercontent.com/'+BASE+p['file'] for p in points])
    large,small = data['points'][:15],data['points'][15:]
    assert len(large)==len(small)==15
    assert all(x['step']*4==y['step'] for x,y in zip(large,small))
    add('longitudinal','EleutherAI · Pythia 160M',url,
        'Five-shot accuracy · 15 checkpoints from step 3,000 through 143,000. Switch to a coarser sample of the same observations.',
        'The sparse sample can hide a temporary dip. Even the denser series cannot resolve what happened between checks. Small movements can reflect evaluation noise.',
        *[curve(points,task,name+' · every '+gap+' steps') for task,name in [('piqa','PIQA'),('arc_easy','ARC-Easy')]
          for points,gap in [(large,'10k'),(large[::2],'20k')]],raw='/data/research-pythia.json')
    add('batch-shift','EleutherAI · Pythia 160M',url,
        'Five-shot evaluation at matched nominal token budgets. The smaller batch takes four updates for each standard update.',
        'Both series use the same number of prompt examples. These runs vary batch size and update count. A data mixture sweep would be needed to find an optimal mix.',
        *[series(name+' · '+str(a['step']//1000)+'k vs '+str(b['step']//1000)+'k steps',
                 ['Standard batch · 2M','Small batch · 0.5M'],[round(r[key]*100,2) for r in (a,b)])
          for name,key in [('PIQA','piqa'),('ARC-Easy','arc_easy')] for a,b in zip(large[::7],small[::7])],
        raw='/data/research-pythia.json',related=True)


if __name__=='__main__':
    def download(path):
        with urlopen('https://raw.githubusercontent.com/'+BASE+path,timeout=30) as response:
            return json.load(response)
    extract(download)
