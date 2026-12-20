"""Small temporal memory and training stability tests using the Learn byte GRU."""
import copy
import json
import random

from research_replay import Model, ROOT, torch, train
from research_controls import update


def directory(seed):
    torch.manual_seed(seed)
    rng = random.Random(seed)
    model = Model()
    opt = torch.optim.AdamW(model.parameters(),lr=.015)
    old = rng.sample(range(8),8)
    new = [(n+3)%8 for n in old]
    text = [f'Station code {k} {year}' for year in (2024,2025) for k in 'ABCDEFGH']
    rows = torch.tensor([list(t.encode()) for t in text])
    target = torch.tensor([48+x for x in old+new])

    def logits():
        h,_ = model.rnn(model.emb(rows))
        return model.out(h[:,-1])

    def train_on(indices):
        opt.zero_grad()
        torch.nn.functional.cross_entropy(logits()[indices],target[indices]).backward()
        opt.step()

    def score():
        with torch.no_grad():
            return (logits().argmax(-1)==target).view(2,8).sum(1).tolist()

    for _ in range(120):
        train_on(list(range(8)))
    baseline = score()
    saved = copy.deepcopy((model.state_dict(),opt.state_dict()))
    runs = []
    for history in (False,True):
        weights,state = copy.deepcopy(saved)
        model.load_state_dict(weights)
        opt.load_state_dict(state)
        for i in range(120):
            train_on([k+(0 if history and (k+i)%2 else 8) for k in range(8)])
        runs.append(score())
    return dict(baseline=baseline,current=runs[0],history=runs[1])


def stress(seed,rate):
    torch.manual_seed(seed)
    model = Model()
    opt = torch.optim.AdamW(model.parameters(),lr=.008)
    pool = torch.cat(train)
    batches = pool[random.Random(seed).choices(range(len(pool)),k=16*72)].split(16)
    for batch in batches[:64]:
        update(model,opt,batch)
    opt.param_groups[0]['lr'] = rate
    losses = []
    changes = []
    for batch in batches[64:]:
        before = torch.nn.utils.parameters_to_vector(model.parameters()).detach()
        losses.append(update(model,opt,batch))
        after = torch.nn.utils.parameters_to_vector(model.parameters()).detach()
        changes.append(((after-before).norm()/before.norm()).item())
    return dict(seed=seed,lr=rate,losses=losses,relative_step=changes[0])


if __name__=='__main__':
    runs = [stress(seed,rate) for seed in range(10) for rate in (.008,.08,.2,.4,.6,.8)]
    # Threshold chosen on seeds 0–4 only. Predict loss above twice the starting value.
    def spike(r):
        return max(r['losses'][1:])>2*r['losses'][0]
    fit,test = runs[:30],runs[30:]
    thresholds = sorted({r['relative_step'] for r in fit})
    cutoff = min(thresholds,key=lambda t:sum((r['relative_step']>=t)!=spike(r) for r in fit))
    counts = [[sum(spike(r)==label and (r['relative_step']>=cutoff)==pred for r in test)
               for pred in (True,False)] for label in (True,False)]
    data = dict(directory=[directory(seed) for seed in range(5)],runs=runs,cutoff=cutoff,counts=counts)
    (ROOT/'research-directory.json').write_text(json.dumps(data,indent=2)+'\n')
