# Research methodology and evidence quality

**Research question:** What opportunity could improve developer understanding across multiple code repositories?

**Collection date:** 18 December 2026. The six products were specified in the project brief; they are not claimed to be the entire market.

## Feature research

Official product documentation and pricing information were used to compare 20 criteria. Source IDs are attached to each described capability in the competitor matrix, and the URL list is in `data/official_sources.csv`. An undocumented or untested feature is not evidence that the capability does not exist. Plan, region, preview status and product lifecycle can influence availability.

## Customer review sample

| Product | Retained records | Source pages |
|---|---:|---|
| GitHub Copilot | 20 | 1, 3 |
| Cursor | 17 | 1, 2 |
| Windsurf | 19 | 1, 2 |
| Amazon Q Developer | 19 | 1, 2 |
| Gemini Code Assist | 19 | 1, 2 |
| Claude Code | 18 | 1, 2 |
| Total | 112 | 12 accessible pages |

Each review entry was identified using the product, review title and date in the retrieved source. Four duplicate entries were omitted; four entries were excluded because their main feedback concerned unrelated workflows (project boards, Amazon Connect, general information search, or marketing content). No platform-wide aggregate counts were added to the review sample. Dates, ratings and original review positions on the source page are retained to support verification; titles and full review text are not redistributed. A small number of review ratings or dates may need fresh confirmation because source pages change.

## Codebook

Assign one primary theme to each review, using its most salient complaint. If several apply, use the complaint most clearly stated or most central to the feedback. If there is no specific complaint, use the separate no-pain category.

| Theme | Definition |
|---|---|
| Accuracy / verification | Incorrect, unsafe, generic or weakly validated code and outputs |
| Context / architecture | Missing repository relationships, prior decisions or project conventions |
| Cost / quota | Pricing, predictable spending or usage limits |
| Reliability / latency | Delay, hangs, bugs, failures or difficult recovery |
| Workflow / integration | IDE, ecosystem, extension or supported technology limits |
| Scope / control | Unwanted edits, intrusive autonomy or approval friction |
| Learning / onboarding | Difficulty getting started, learning interface or describing problems |
| Support / documentation | Inadequate support or product guidance |
| No specific pain reported | No complaint identified; excluded from the eight pain-point themes |

The eight pain-point themes cover 108 records, with 4 reporting no specific pain. Percentages use 112 as denominator. Each selected opportunity maps to one primary theme, and the corresponding count determines its rank among the five selected opportunities. Integration, onboarding and support were not selected for the shortlist; ranking is not a claim that those issues are less strategically important.

## Validation plan

Interview developers using multi-repository projects and test a read-only prototype on identical tasks with a known dependency answer key. Compare correct dependency identification, elapsed time to a correct answer, validity of source citations, and access-control incidents. User interviews, experiments and measured impact remain unperformed. Review the sources and the classifications yourself before making a personal claim in an interview.

