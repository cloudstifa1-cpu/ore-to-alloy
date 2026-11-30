# Ore to Alloy — rules and map for Claude

Read this first in any new chat. Update the "Done" and "Next" lists at the end of every work session.

## What it is
Metallurgy study app for Raven's dad's students, to study on their own during or after class.
Assaying (mostly gold), extraction, smelting, refining, every major metal, chemistry of *why* things happen, glossary.
Free for anyone. Only no-cost places to publish it.

## Key rules
- Add features, never remove existing ones (unless Raven says so).
- Every feature gets tests (`source/test.py`).
- Edit only the parts that need changing.
- Big, bright, high-contrast text. Phone-first (Android and iPhone), desktop works well enough.
- Extremely detailed content. Dad doesn't add content himself.
- No quiz section (removed: people found it confusing).
- This repo is public on purpose (GitHub Pages). Don't make it private.

## How it's built
- Edit files in `source/src/` (content is in `source/src/data/`).
- Push to `main` → GitHub Actions runs `source/build.py`, runs `source/test.py`, and saves the rebuilt files to `main`.
- GitHub Pages serves the repo root: https://cloudstifa1-cpu.github.io/ore-to-alloy/
- Bump `VERSION` in `source/build.py` when content changes so phones get the new offline copy.

## Done
- Full content sections 01–10 (foundations, assay & gold, extraction, compounds, physical, metals, guides, glossary, images, diagrams).
- Installs to home screen, works offline.
- Renamed from Gold Forge (dad said it wasn't accurate).

## Next
- (Raven to fill in)
