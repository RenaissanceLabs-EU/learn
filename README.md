# Renaissance Labs · Learn

Films and lessons on how language models are trained and how human minds work. Static site, built with plain Python.

```
content/lessons/*.md     written lessons (front matter + light Markdown; format in content/BRIEF.md)
content/films/*.json     catalogue entry per film (title, chapters, takeaways, sources)
data/transcripts/        scene starts and timed narration lines, from the film sources (tools/ingest_films.py)
data/site.json           media base URL for the video files
tools/build.py           generates the site into the repo root
tools/make_og.py         renders social preview images with headless Chrome
tools/serve.py           local preview server with Range support (video seeking)
```

```bash
python3 tools/ingest_films.py     # needs the film folders next to this repo; links media/<id>.mp4 for local preview
python3 tools/build.py
python3 tools/make_og.py          # optional, resumable
python3 tools/serve.py 8791       # http://localhost:8791
```

Videos are not stored in this repository (about 2 GB). The player reads `<media_base>/<film-id>.mp4`; set `media_base` in `data/site.json` to wherever the files are hosted.

## Open Research

The interactive training loop lives at `/research/`. Learn builds the page with its own navigation and indexes each question for site search. The checked-in reader and data work without a second checkout.

To refresh from a built [Open Research export](https://github.com/RenaissanceLabs-EU/open-research), run `python3 tools/research.py ../open-problems` from the Learn root, then rebuild Learn. The importer refreshes the briefs, exercises and template. Keep Learn-specific links and styles in `tools/research.py`, `research/learn.js` and `research/learn.css`. Check the generated diff before committing, since the full site builder recreates directories including notes.

### Reported results

Run `python3 tools/evidence.py` to validate the curated question mappings. Run the following to rebuild only the research page and its evidence batches.

```sh
PYTHONPATH=tools python3 -c 'import build; build.research.build(build.page, build.load_lessons()[0])'
```

The mappings read public Learn run records, recipe checks and experiment summaries. External values are transcribed from the cited paper pages. Keep the table, units, experiment conditions and limitations together. Check the original source again before revising a chart. Do not treat a similar task or a simulated exercise as a measured result for a proposed experiment. Public NAISS runs and Renaissance Labs studies are separately attributed.

The Learn reader in `research/app.js` owns filtering and the exercise switch. Importing a fresh snapshot keeps that reader and refreshes the content, exercise definitions and base styles. Commit the generated `research/index.html` and `research/briefs/evidence-*.json` alongside changes to the mappings.

Paper comparisons in `tools/field_results.py` include the PDF page and the measured conditions. Use `related=True` when a comparison only informs part of a decision. A question with exclusively related studies appears in the related evidence filter. Questions with no matched observations keep the practice exercise alone.

To reproduce the EleutherAI subset, run `python3 tools/pythia_results.py` with internet access and inspect the diff in `data/research-pythia.json` before rebuilding. The extractor reads five-shot PIQA and ARC-Easy accuracy from 30 checkpoint logs pinned to one Pythia revision. The coarser series subsamples the same observations. The two batch sizes are compared at a 1:4 update ratio for equal nominal token counts.
