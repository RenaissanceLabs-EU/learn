"""Measure exact retrieval after a one-character typo in Learn transcript words."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent
words = set()
for path in sorted((root/'transcripts').glob('*.json')):
    for scene in json.loads(path.read_text())['scenes']:
        for _, line in scene['lines']:
            words.update(re.findall(r'\b[a-z]{6,}\b', line.lower()))


def probe(word, width):
    keys = {word[i:i+width] for i in range(len(word)-width+1)}
    retained = []
    for i in range(len(word)):
        edited = word[:i]+word[i+1:]
        retained.append(sum(k in edited for k in keys)/len(keys))
    return sum(retained)/len(retained)


results = {k:[probe(w,k) for w in sorted(words)] for k in [2,3,4,5]}
summary = dict(words=len(words),retention={k:sum(v)/len(v) for k,v in results.items()})
(root/'research-lookup.json').write_text(json.dumps(summary,indent=2)+'\n')
