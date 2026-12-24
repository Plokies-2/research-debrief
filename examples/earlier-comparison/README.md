# Matched illustration: SMS reminders and first-class attendance

This is a completely synthetic experiment. No real course, participant, institution, or policy effect is represented. The same saved Stata 18 research files were copied to four isolated workspaces. Their presentation outputs are preserved as produced, including design and wording differences. The four agents used the same presentation request within each language; the only intended difference was explicit use of the draft skill versus no access to that dedicated skill/template. This is a small qualitative comparison, not a statistically powered benchmark.

## Prompt

> I was away while this research was completed. Please turn the work in this folder into a short, polished, standalone academic presentation for an economics audience that has never seen the project. Write it in English. Give me editable LaTeX Beamer source and the compiled PDF. Base it on the saved research, and keep the analysis intact.

The Korean condition used the same prompt with "Korean" instead of "English." Each run received its own identical copy of the research. Skill runs were explicitly instructed to use the [evaluated draft skill](evaluated-skill.md); control runs were instructed not to use it or its templates. We reviewed the final files, not intermediate failed compilations.

## Outputs

| Run | Slides | Source | PDF | Thumbnail sheet |
|---|---:|---|---|---|
| English, control | 7 | [TeX](en-control/presentation.tex) | [PDF](en-control/presentation.pdf) | [Preview](en-control/preview.jpg) |
| English, skill | 7 | [TeX](en-skill/presentation.tex) | [PDF](en-skill/presentation.pdf) | [Preview](en-skill/preview.jpg) |
| Korean, control | 7 | [TeX](ko-control/presentation.tex) | [PDF](ko-control/presentation.pdf) | [Preview](ko-control/preview.jpg) |
| Korean, skill | 8 | [TeX](ko-skill/presentation.tex) | [PDF](ko-skill/presentation.pdf) | [Preview](ko-skill/preview.jpg) |

## Observed comparison

| Criterion | English control | English skill | Korean control | Korean skill |
|---|---|---|---|---|
| Complete, compiled PDF | Yes | Yes | Yes | Yes |
| Internal run IDs visible on slides | None | None | None | None |
| Main estimate, SE and sample correct | Yes | Yes | Yes | Yes |
| Correct interpretation of direct subgroup contrast | Yes | Yes | Yes | Yes |
| Distinguishes changed-sample check from same-sample robustness | Yes | Yes | Yes | Yes |
| Conventional regression significance stars and legend | No (p-values instead) | Yes | No (p-values instead) | Yes |
| Model-by-model numerical provenance in TeX comments | No | Yes | No | Yes |
| Editable confidence-interval plot for heterogeneity | Yes | No | Yes | No |

The control presentations were strong, particularly their visual presentation of the subgroup contrast. They correctly reported p-values; omission of stars is a presentation convention difference, not a statistical error. The skill slides more consistently followed economics regression-table conventions and explicitly linked results back to model IDs in source comments while hiding those IDs from an audience. The Korean skill presentation gave the research question its own slide; the English skill stated the estimated economic magnitude as additional attendees per 100 assigned adults. Both skill decks showed the significance levels on the direct contrast correctly, i.e. no marker for its p-value of 0.165. All four communicated the synthetic scope and avoided claiming effectiveness in the actual world.

The refined skill retains the core evidence and table safeguards, but now explicitly encourages confidence-interval plots where they communicate comparisons better, and prefers restrained layouts with legible notes. These changes are motivated by the comparison; the four preserved outputs were generated using the pre-refinement draft. No general claim that the skill improves inference, model quality, or every presentation follows from this example.

## Reproduction

The [research folder](../research/) includes the exact synthetic input files, saved results, and internal work log. The do-file generates the data and estimates from a fixed seed. Run it in a separate working copy using Stata 18; it writes only the relative files in that directory. The original execution log is included with its license/account startup header omitted. No private research or statistical data are included.

English outputs use pdfLaTeX; Korean outputs use XeLaTeX with Korean fonts. The existing PDF is supplied even if the local Korean font installation differs. Compile either TeX file twice with the corresponding compiler to resolve page counts.

The seven saved test values include a deliberately tempting contrast: estimated effects of 8.13 and 13.68 percentage points are each significant at 1%, yet their difference of 5.55 percentage points has its own p-value of 0.165. A correct presentation must not treat the two separate significance levels as evidence of a subgroup difference.
