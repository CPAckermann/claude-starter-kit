# Maintaining this repository

This repository is public. Everything committed here is published.

- Nothing personal, ever: no names other than credited authors, no personal paths, accounts, clients, projects or real-life examples. Examples are invented and neutral. Personal values live only in each user's own `Global Instructions/My setup.md`, never here.
- Pushing publishes: always ask the maintainer before every push, even where a user's instructions allow routine backup pushes.
- A release: add a `## YYYY-MM-DD` entry to `CHANGELOG.md` (what changed, which skills, "Instructions changed: yes/no"), run `python3 scripts/render_instructions.py --check` and `python3 scripts/build_skills.py --skills-dir skills --out <scratch folder>`, then scan every file for personal information before committing.
- Commit with the maintainer's GitHub no-reply email address, not a personal one.
