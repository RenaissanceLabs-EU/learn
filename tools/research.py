"""Integrate the static Open Research export into Learn's page and search templates."""
import hashlib
import json
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'research'
TEMPLATE = ROOT / 'content' / 'research.html'
LESSONS = {
    'data': 'pretraining-data', 'tokens': 'tokens', 'arch': 'attention-and-the-transformer',
    'base': 'base-training', 'mid': 'post-training', 'sft': 'supervised-fine-tuning',
    'align': 'preference-tuning-and-rl', 'rl': 'preference-tuning-and-rl',
    'inference': 'inference-and-sampling', 'eval': 'evaluation',
}
DESCRIPTION = 'Explore the training loop through interactive experiments on data quality, model training, checkpoint recovery and evaluation.'


def sync(source):
    """Import a built snapshot. Normal Learn builds need no external checkout."""
    OUT.mkdir(exist_ok=True)
    (OUT / 'briefs').mkdir(exist_ok=True)
    html = (source / 'index.html').read_text()
    content = html.split('<main>')[1].split('</main>')[0]
    TEMPLATE.write_text(content.strip() + '\n')
    for name in ['catalog.json', 'questions.json', 'app.js', 'lessons.js']:
        shutil.copyfile(source / name, OUT / name)
    for name in {str(q['batch']) + '.json' for q in catalog()}:
        shutil.copyfile(source / 'briefs' / name, OUT / 'briefs' / name)
    css = (source / 'style.css').read_text()
    # Keep the site's fonts and header. Scope the reader's generic button and layout rules.
    css = css[css.index(':root{--bronze:'):]
    css = css.replace(':root{', ':scope{').replace('main,nav,footer{', ':scope{')
    css = css.replace('body:not(.indexMode)', ':scope:not(.indexMode)')
    (OUT / 'style.css').write_text('@scope (#main) {\n' + css + '\n}\n')


def catalog():
    return json.loads((OUT / 'catalog.json').read_text())


def entries():
    yield dict(t='Research', title='Open Research', url='/research/', s=DESCRIPTION, x=DESCRIPTION.lower())
    for q in catalog():
        yield dict(t='Research', title=q['question'], url='/research/#'+q['id'],
                   s=q['area'], x=' '.join((q['area'], q['topic'], q['papers'], q['id'])).lower())


def related(lesson):
    if lesson == 'when-training-breaks':
        return '<p><a href="/research/#checkpoint-health">Try the checkpoint recovery exercise →</a></p>'
    stages = [stage for stage, name in LESSONS.items() if name == lesson]
    if not stages:
        return ''
    return '<p>Explore Open Research · ' + ' · '.join(
        f'<a href="/research/?stage={s}">{STAGE_NAMES[s]} experiments →</a>' for s in stages) + '</p>'


if __name__ == '__main__':
    sync(Path(sys.argv[1]))
else:
    STAGES = json.loads((OUT / 'questions.json').read_text())['stages']
    STAGE_NAMES = {key: value[0] for key, value in STAGES.items()}


def build(page, lessons):
    links = {k: [slug, lessons[slug]['title']] for k, slug in LESSONS.items()}
    files = ['style.css', 'learn.css', 'lessons.js', 'app.js', 'learn.js']
    version = hashlib.sha256(b''.join((OUT / f).read_bytes() for f in files)).hexdigest()[:10]
    extra = f'<link rel="stylesheet" href="/research/style.css?v={version}">\n'
    for name, data in [('stages', STAGES), ('course-links', links)]:
        extra += f'<script type="application/json" id="{name}">{json.dumps(data)}</script>\n'
    extra += f'<link rel="stylesheet" href="/research/learn.css?v={version}">\n'
    for f in files[2:]:
        extra += f'<script defer src="/research/{f}?v={version}"></script>\n'
    page('/research/', 'Open Research · Learn · Renaissance Labs', DESCRIPTION,
         TEMPLATE.read_text(), extra=extra, body_class='research')
