# Design guide

## Grid

The standard widescreen canvas measures 960 × 540 pt (33.87 × 19.05 cm). Coordinates originate at the upper left. For a 1280 × 720 px canvas, multiply positions by 4/3. Font sizes refer to PowerPoint points.

| Element | Specification |
| --- | --- |
| Content | Align titles, tables, rules and sources to the same margins at x = 61 and 899. |
| Title | Start at y = 78. A single left-aligned line preserves the space above the diagram. |
| Context | A short explanatory line may begin at y = 119–125. Otherwise distribute the available space around the diagram. |
| Diagram | Reserve y = 145–470. A timeline may occupy a narrow central band. A comparison may span the full content width. |
| Sources | Draw a light rule between the margins at y = 499. Begin the source line at y = 511. Separate references with a middle dot. Extend the area upwards if necessary. |
| Opening slide | Choose an [opening layout](#opening-layouts). Keep the content margins and allow the background to extend to the edges. |
| Discussion slide | Centre a single question on white. Omit the standard title and source areas. |

## Opening layouts

Use the deck’s own grid, fonts and colour assignments. The measurements below follow the standard canvas. The first four layouts appear on the [opening sheet](openings.png). The fifth appears on the [structure sheet](structure.png).

| Layout | When to use it | Composition |
| --- | --- | --- |
| Wide title | A long title, a formal report or a simple opening on white | On white, align the navy title at x = 61. Break long titles into natural phrases across the full width. Use a fine rule between the margins above the subtitle and byline. If both are absent, omit the rule and centre the title vertically. |
| Centred title | A short topic, claim or opening question | Centre one block on navy. Set the title in white, with a smaller subtitle or byline in pale blue beneath it. |
| Sequence | The talk follows distinct stages | Set the title and supporting text on navy above y = 324. In the white area below, place three or four named stages along a thin line, borrowing the markers and order from the process or timeline slide. |
| Comparison | Two options, methods or periods frame the talk | Start with the title on white. Below it, place the two names in equal panels between the margins. Use the same order and fills as the comparison slide, typically pale blue and green. |
| Theme split | Two or three distinct themes need a short introduction | Use white to x = 529 and navy to the right edge. Vertically centre the left-aligned title block in the white area. Align the theme labels in a single column on navy with optional icon positions. |

Use only themes, stages and comparisons the deck actually covers. A short title alone works in either typographic layout. If the last deck used a centred title, try a wide title on white, and vice versa. Include a subtitle, attribution or approved logos only when called for. Align logos along a common baseline. Rebalance the remaining text when an element is absent.

## Typography

Use Aptos Display Bold for titles and the closing question. Use Aptos for supporting text. If unavailable, select a sans serif alternative such as Arial and review line breaks. Maintain the same hierarchy on white and coloured backgrounds.

| Role | Size and treatment |
| --- | --- |
| Opening title | 100–145 pt for a short title with room to spare. For a long title or a smaller panel, start at 54–80 pt and adjust to fit. Use 25–26 pt for the subtitle and 17 pt for attribution. |
| Slide title | 27 pt, bold, navy. State the subject, finding or central question. |
| Section heading | 19–23 pt, usually bold. |
| Labels and explanations | 15–18 pt. Secondary labels may use 13.5–15 pt. Align explanations left and centre short node labels where appropriate. |
| Key figure | Approximately 32 pt including the unit. A single percentage may be larger. |
| Source line | 11–11.5 pt in slate grey. |
| Closing question | Up to 100 pt for a short question. |

## Colour and form

| Role | Palette | Application |
| --- | --- | --- |
| Background and emphasis | `#FFFFFF`, `#0B2A44` | White canvas with navy titles, central nodes and selected steps. Use white text on navy and `#BFD0DE` for secondary text. |
| Text and connectors | `#213C50`, `#345267`, `#171717` | Dark text and fine connectors in `#526D80`. |
| Primary group | `#D8E5EF`, `#E8F3FE` | Related roles, steps or measures. |
| Secondary group | `#DDECE6`, `#DEF3E5` | A second method, role or outcome. Preserve the mapping across slides. |
| Additional category or exception | `#F9E2E3`, `#AF522F` | Pale pink for a third category. Reserve terracotta for a significant exception or change. |
| Supporting elements | `#F3F5F7`, `#E5E9EF`, `#556573` | Neutral panels, fine rules and source text respectively. |

Use flat rectangles, white space and thin connectors. Distinct shapes should convey meaning. A cylinder can represent a database, a ring can show shared responsibility and a dot array can express a proportion. Photographs are appropriate when recognition of a specific object, person or location matters.

## Icon placeholders

Dashed squares on the sheets mark optional space for editable icons. In a reusable template, give each slot a descriptive name tied to its label. In a finished deck, replace it only when a symbol helps the audience recognise that particular concept. Otherwise remove the slot and align the text to the freed edge. Keep one monochrome icon style, size and stroke weight across the deck. Use navy on light fills and white on navy. Keep the label readable without the icon.
