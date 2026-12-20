"""Run from the Learn checkout with CPU PyTorch. No downloads or GPU required."""
import hashlib
import io
import json
import random
from pathlib import Path

import torch
from torch import nn

ROOT = Path(__file__).resolve().parent
torch.set_num_threads(1)
torch.use_deterministic_algorithms(True)


def corpus(names):
    text = []
    for name in names:
        doc = json.loads((ROOT / 'transcripts' / (name+'.json')).read_text())
        text += [line[1] for scene in doc['scenes'] for line in scene['lines']]
    raw = '\n'.join(text).encode()
    return torch.tensor(list(raw[:len(raw)//49*49])).view(-1,49)


train = [corpus(names.split()) for names in (
    'rl-scaling open-models gpu-hardware frontier-training post-training',
    'attachment shame present not-alone emotion-regulation')]
held = [corpus(['inkling']), corpus(['burnout'])]


class Model(nn.Module):
    def __init__(self):
        super().__init__()
        self.emb = nn.Embedding(256,16)
        self.rnn = nn.GRU(16,32,batch_first=True)
        self.out = nn.Linear(32,256)

    def forward(self, batch):
        h,_ = self.rnn(self.emb(batch[:,:-1]))
        return nn.functional.cross_entropy(self.out(h).flatten(0,1),batch[:,1:].flatten())


def run(seed, percent, size, replay=False):
    torch.manual_seed(seed)
    rng = random.Random(seed)
    model = Model()
    optimizer = torch.optim.AdamW(model.parameters(),lr=.008)
    pool = torch.cat(train)
    n = 2048*percent//100
    ids = rng.choices(range(len(train[0])),k=n)+rng.choices(range(len(train[0]),len(pool)),k=2048-n)
    rng.shuffle(ids)
    batches = pool[ids].split(size)
    mid = len(batches)//2

    def fit(groups):
        for batch in groups:
            optimizer.zero_grad()
            model(batch).backward()
            optimizer.step()

    @torch.no_grad()
    def score():
        return [model(batch).item() for batch in held]

    fit(batches[:mid])
    if not replay:
        fit(batches[mid:])
        return score()
    stream = io.BytesIO()
    torch.save((model.state_dict(),optimizer.state_dict()),stream)
    saved = stream.getvalue()
    fit(batches[mid:])
    ref = nn.utils.parameters_to_vector(model.parameters()).detach().clone()
    result = {}
    tail = list(batches[mid:])
    shuffled = tail.copy()
    rng.shuffle(shuffled)
    for name,groups in [('uninterrupted',None),('restored',tail),('shuffled',shuffled),('missing_optimizer',tail)]:
        if groups is not None:
            weights,state = torch.load(io.BytesIO(saved),weights_only=True)
            model.load_state_dict(weights)
            optimizer = torch.optim.AdamW(model.parameters(),lr=.008)
            if name!='missing_optimizer':
                optimizer.load_state_dict(state)
            fit(groups)
        current = nn.utils.parameters_to_vector(model.parameters()).detach()
        result[name] = dict(loss=score(), changed=(current!=ref).sum().item(),
                            distance=(current-ref).norm().item(), parameters=ref.numel())
    assert result['restored']==result['uninterrupted']
    return result


if __name__=='__main__':
    data = dict(torch=str(torch.__version__),corpus_sha256=[hashlib.sha256(bytes(x.flatten().tolist())).hexdigest() for x in train+held],runs=[])
    for seed in range(5):
        replay = run(seed,50,16,True)
        sweep = {str(size):[run(seed,p,size) for p in (0,25,50,75,100)] for size in (8,32)}
        data['runs'].append(dict(seed=seed,replay=replay,sweep=sweep))
        print(seed,replay,flush=True)
    (ROOT/'research-replay.json').write_text(json.dumps(data,indent=2)+'\n')
