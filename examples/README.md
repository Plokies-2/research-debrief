# Ordinary PDF request vs Research Debrief

This is a matched, qualitative illustration using the same saved synthetic Stata research as the [earlier explicit-slide comparison](earlier-comparison/README.md). The independent runs received the same user request in each language, with the only intended difference being access to/use of the slide skill. The original estimates and inputs remained unchanged.

## Exact user requests

English: “Summarize the results in a PDF.”

Korean: “결과를 PDF로 정리해.”

The control runs did not use the specialized slide skill or its templates; they independently generated prose-and-table PDFs. The treatment runs used the blue Madrid Beamer skill and generated editable TeX plus PDF. Minor trigger and seminar-flow guidance was refined afterward; the comparison is preserved as produced.

| Language | Before PDF | After PDF | After TeX |
|---|---|---|---|
| English | [1-page report](english/before/report.pdf) | [5 slides](english/after/slides.pdf) | [TeX](english/after/slides.tex) |
| Korean | [2-page report](korean/before/report.pdf) | [6 slides](korean/after/slides.pdf) | [TeX](korean/after/slides.tex) |

The main estimated effect is approximately 10.89 percentage points. The subgroup effects are each significant at 1%, but their direct contrast has a p-value of about 0.165. All four runs reported the main result and correctly cautioned against treating the subgroup contrast as significant. The slide runs used verified conventional regression stars and parenthesized SEs; the ordinary reports used p-values, SE columns, and confidence intervals. All four resisted overclaiming from synthetic data. This example illustrates a difference in delivery format, not a guarantee that one approach is more accurate in general.

## Reproduce the saved research

The identical [synthetic source files](research) include the seeded Stata do-file, input data, saved estimates, and internal work log. For either original control builder, copy those research files and the corresponding Python script into a separate working folder, install its ordinary dependencies if needed, then run the script there. Original generated reports have been renamed report.pdf for consistent links. The after sources compile with pdfLaTeX (English) or XeLaTeX/ko.TeX (Korean). Two compiler passes are needed for correct frame counts. PDFs are provided so they can be opened without building.

No real participants, locations, or policy effects are represented. There is one paired example per language, so this is not a statistically powered test.
