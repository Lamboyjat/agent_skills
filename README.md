# agent_skills

Personal collection of skills for Codex and Claude Code. Each directory in [skills](skills) contains a `SKILL.md` entry point and any references, assets, or scripts it needs.

## Use a skill

Choose a folder from `skills/`. Copy the whole folder into `~/.agents/skills/` for Codex or `~/.claude/skills/` for Claude Code. A checkout can also serve both tools through directory links. Keep the checkout in a stable location when using links.

For example, invoke [coding-style](skills/coding-style/SKILL.md) with `$coding-style` in Codex or `/coding-style` in Claude Code. Other agents can read the same Markdown instructions directly.

## Browse

- [Coding style](skills/coding-style/SKILL.md), [codebase design](skills/codebase-design/SKILL.md), and [test-driven development](skills/tdd/SKILL.md) guide implementation and review.
- [Research](skills/research/SKILL.md), [teach](skills/teach/SKILL.md), and [handoff](skills/handoff/SKILL.md) support longer-running work.
- [Observation log](skills/observation-log/SKILL.md) and [observation review](skills/observation-review/SKILL.md) capture and review working notes. These are the standalone skills from the working-notes plugin.
- [Visual Core](skills/visual-core/SKILL.md) uses the [Novia visual-core toolkit](https://github.com/NoviaIntSysGroup/visual-core) for HTML decks and code-authored diagrams or figures. For an editable canvas, use [Excalidraw publication](skills/excalidraw-publication/SKILL.md).
- [All skills](skills) includes agent frameworks, document tooling, and presentation design.

## Reference material

[Writing Great Skills](docs/writing-great-skills/README.md) is available for reading without installing a command. For active guidance when editing skills, use [writing-for-agents](skills/writing-for-agents/SKILL.md).

## Sources and licenses

This collection includes local adaptations. Retain the applicable notices when reusing files.

- The Matt Pocock engineering and productivity skills include `grilling`, `grill-with-docs`, `domain-modeling`, `codebase-design`, `setup-matt-pocock-skills`, `tdd`, `improve-codebase-architecture`, `to-issues`, `to-prd`, `triage`, `wayfinder`, `edit-article`, `handoff`, `prototype`, `teach`, and the skill-writing guides. [Upstream](https://github.com/mattpocock/skills) · [MIT notice](licenses/mattpocock-skills.txt)
- The `ax-*` skills come from the AX testing project. [Upstream](https://github.com/Novia-RDI-Seafaring/ax-testing) · [MIT notice](licenses/ax-testing.txt)
- The `observation-*` skills come from Claude Working Notes. [Upstream](https://github.com/NoviaIntSysGroup/claude-working-notes) · [MIT notice](licenses/claude-working-notes.txt)
- The OpenAI skills carry their individual license files. [ChatGPT Apps](skills/chatgpt-apps/LICENSE.txt) · [Jupyter Notebook](skills/jupyter-notebook/LICENSE.txt) · [PDF](skills/pdf/LICENSE.txt)
- The Excalidraw skill includes the [Lucide icon license](skills/excalidraw-publication/assets/lucide-license.txt). Institution-specific branding and marks retain their respective ownership.
