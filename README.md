# Efficient Notes Taking Skill

A reusable learning-note workflow combining **simple capture and retrieval**, **source-aware material organization**, and **technical correctness checks**, with a **Notion incremental-update adapter**.

## Capabilities

- Capture useful explanations from conversations and organize folders of PDF, PPT, DOCX, Markdown and course materials (provided suitable document extraction tools are available).
- Preserve existing notes, images, provenance, uncertainty, and user edits.
- Check mathematical derivations for assumptions, missing steps, symbol consistency and limiting cases.
- Create question-driven concept links and track unanswered questions.
- Map equations to code variables, shapes and implementation.
- Read and incrementally update existing Notion pages; verify the resulting write when a Notion connector is available.
- Keep review lightweight; avoid overengineering.

## Structure

```text
SKILL.md
README.md
REFERENCES.md
LICENSE
licenses/
references/
  material-workflow.md
  technical-quality.md
  notion-adapter.md
examples/
  diffusion-score-matching.md
scripts/
  validate_notes.py
tests/
  test_validate_notes.py
```

## Example usage

> Read my existing Notion page named diffusion. Organize our questions about SDE, Score Matching, conditional versus marginal scores, and classifier-free guidance. Preserve existing images and append a dated note; check derivations and report the saved page link.

> Given this lecture folder, index documents, extract original questions, organize chapter notes and flag uncertain OCR/formula passages.

## Setup

Clone or copy this repository to a skill directory supported by your agent, and load `SKILL.md`. For ChatGPT, the Notion connector must be available and authorized; this repository is **not itself a Notion plugin or authentication mechanism**. For local PDF/PPT/DOCX ingestion, install an appropriate document extraction capability.

```bash
git clone https://github.com/williamIIliu/efficient_notes_taking_skill.git
cd efficient_notes_taking_skill
python -m unittest discover -s tests -v
```

## Design constraints

This is an independently authored adaptation. It references but does not vendor the upstream scripts or document-processing skills. The checker is heuristic and **cannot certify mathematical truth**. Real Notion writes depend on the connected runtime and should be tested with a disposable page.

See [REFERENCES.md](REFERENCES.md) for credits and licensing.
