# Presentation Design

A Codex skill for designing PowerPoint presentations. The layout catalogue covers 24 ways to present project structures, comparisons, processes, data, plans and conclusions.

![Title slide, project structure, shared responsibilities and milestones](references/structure.png)

![Decision branches, parallel tasks, feedback loops and handovers](references/processes.png)

![Rankings, trends, paired observations and proportions](references/data.png)

## Installation

The following PowerShell command installs the skill in the local Codex skills directory.

```powershell
git clone https://github.com/TC0110/presentation-design.git "$HOME\.codex\skills\presentation-design"
```

The skill is available as `$presentation-design` in a new Codex session. Slide creation and export require a compatible presentation tool.

## Documentation

The [layout catalogue](references/layouts.md) pairs each diagram with a question it can answer. The [design guide](references/design.md) specifies the grid, typography, colour palette and spacing.

## Development

Provision development dependencies with `python -m pip install --only-binary=:all: -r requirements-dev.txt` using Python 3.11 or later before offline work. Run `python -B tools/verify.py` from the repository root. The checks cover skill metadata, catalogue positions, local Markdown references, PNG decoding and decoder regression tests. Review reference sheets visually for layout and legibility.

See the [development isolation guide](docs/development-isolation.md) for unattended work. After publishing the workflow, require the `verify-skill` check and pull requests in the protection rules for `main`. Review bypass permissions.
