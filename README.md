# Presentation Design

A Codex skill for designing PowerPoint presentations. The layout catalogue covers 28 ways to open a talk and present project structures, comparisons, processes, data, plans and conclusions.

## Five opening layouts

The skill picks a cover to suit the material and carries the typography, colours and margins of the content slides through to the opening. You can also request **Wide title**, **Centred title**, **Sequence**, **Comparison** or **Theme split** by name.

![Wide title and Centred title above Sequence and Comparison](references/openings.png)

**Theme split** appears at the top left below. Dashed squares reserve space for optional icons. Finished slides use symbols that fit the subject or omit them entirely.

![Theme split, project structure, shared responsibilities and milestones](references/structure.png)

## Processes and data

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
