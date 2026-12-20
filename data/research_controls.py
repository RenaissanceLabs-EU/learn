"""Small CPU controls. Run beside research_replay.py. Inputs are Learn transcripts."""
import io
import json
import os
import random
import tempfile
import time

from research_replay import Model, ROOT, torch, train


def update(model, opt, batch):
    opt.zero_grad()
    loss = model(batch)
    loss.backward()
    opt.step()
    return loss.item()


def experiment(seed):
    torch.manual_seed(seed)
    rng = random.Random(seed)
    model = Model()
    opt = torch.optim.AdamW(model.parameters(),lr=.008)
    pool = torch.cat(train)
    batches = pool[rng.choices(range(len(pool)),k=16*224)].split(16)
    for batch in batches[:96]:
        update(model,opt,batch)
    saved = io.BytesIO()
    torch.save((model.state_dict(),opt.state_dict()),saved)

    def restore():
        saved.seek(0)
        weights,state = torch.load(saved,weights_only=True)
        model.load_state_dict(weights)
        opt.load_state_dict(state)

    result = {}
    replay = []
    for case in ('control','reversed_bytes','high_lr'):
        restore()
        if case=='high_lr':
            opt.param_groups[0]['lr'] = .8
        trace = []
        for i,batch in enumerate(batches[96:112]):
            if i==1 and case=='reversed_bytes':
                batch = batch.flip(1)
            trace.append(update(model,opt,batch))
        replay.append(trace)
    result['stress'] = replay

    # Fictional key-value pairs, one line each. Score the final code digit.
    keys = list('ABCDEFGH')
    digits = rng.sample(range(10),len(keys))
    rows = torch.tensor([list(f'The secret digit assigned today to station {k}{d}'.encode()) for k,d in zip(keys,digits)])
    def recall():
        with torch.no_grad():
            h,_ = model.rnn(model.emb(rows[:,:-1]))
            logits = model.out(h[:,-1])
            return dict(correct=(logits.argmax(-1)==rows[:,-1]).sum().item(),
                        loss=torch.nn.functional.cross_entropy(logits,rows[:,-1]).item())
    memory = []
    for gap in (1,4,8):
        restore()
        stream = iter(batches[96:])
        checks = []
        for i in range(128):
            if i in {63-j*gap for j in range(8)}:
                batch = rows
            else:
                batch = next(stream)
            if batch is not rows:
                update(model,opt,batch)
            else:
                opt.zero_grad()
                h,_ = model.rnn(model.emb(rows[:,:-1]))
                torch.nn.functional.cross_entropy(model.out(h[:,-1]),rows[:,-1]).backward()
                opt.step()
            if i in (63,71,95,127):
                checks.append(recall())
        memory.append(checks)
    result['memory'] = memory
    timings = {}
    for period in rng.sample([4,16,64],3):
        restore()
        stalls = []
        with tempfile.TemporaryDirectory() as tmp:
            start = time.perf_counter()
            for step,batch in enumerate(batches[96:160],1):
                update(model,opt,batch)
                if step%period==0:
                    before = time.perf_counter()
                    with open(os.path.join(tmp,str(step)),'wb') as f:
                        torch.save((model.state_dict(),opt.state_dict(),step),f)
                        f.flush()
                        os.fsync(f.fileno())
                    stalls.append(time.perf_counter()-before)
            timings[period] = dict(elapsed=time.perf_counter()-start,stalls=stalls)
    result['saves'] = timings
    return result


if __name__=='__main__':
    data = [experiment(seed) for seed in range(5)]
    (ROOT/'research-controls.json').write_text(json.dumps(data,indent=2)+'\n')
