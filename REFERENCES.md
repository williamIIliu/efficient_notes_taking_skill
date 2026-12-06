# Sources, Adaptation, and Licensing

This project is independently authored, inspired by two public MIT-licensed Skills. Attribution to the original authors is required; the new project is not their official release.

## 1. note-taking-system — Mohit Aggarwal
- Project: https://github.com/mohitagw15856/pm-claude-skills
- Skill: https://github.com/mohitagw15856/pm-claude-skills/blob/main/skills/note-taking-system/SKILL.md
- License: MIT; copyright (c) 2026 Mohit Aggarwal.
- Referenced ideas: low-friction capture, note findability, lightweight review habits, matching note structure to user intent, avoiding overly elaborate organization.
- Local retained license: [licenses/UPSTREAM-MOHIT-MIT.txt](licenses/UPSTREAM-MOHIT-MIT.txt)

## 2. note-organizer — Renakoni
- Project: https://github.com/Renakoni/note-organizer
- Skill: https://github.com/Renakoni/note-organizer/blob/main/SKILL.md (v4.4 at time inspected)
- License: MIT; copyright (c) 2026 Renakoni.
- Referenced ideas: source hierarchy, material inventory, chapter inference, original-question extraction, provenance and uncertainty tracking, incremental vault updates, index and validation.
- Local retained license: [licenses/UPSTREAM-RENAKONI-MIT.txt](licenses/UPSTREAM-RENAKONI-MIT.txt)
- The original project's dependent document skills, scripts and utilities are **not included**.

## 3. New adaptations in this repository
1. Mathematical derivation completeness review, including assumptions, dimensional checks, nontrivial steps and edge cases.
2. Question-driven concept graph: question → answer → derivation → distinction → related concepts → open questions.
3. Formula-to-code traceability: notation → variable → tensor shape → implementation → test evidence.
4. Notion-specific adapter: exact-page identification, preserving existing blocks/media, targeted inserts/updates, verification and safe failure handling.
5. Worked diffusion example and a minimal heuristic note validator.

## 4. License obligations
The overall new repository is provided under MIT. Original authors' MIT notices are retained in `licenses/`. If you later copy substantial verbatim original code or documentation into this repository, preserve the matching copyright and license notice. Mentioning sources does not imply endorsement by their maintainers.

External document-handling tools have their own separate licenses and are not relicensed here.
