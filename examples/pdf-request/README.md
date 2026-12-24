# Ordinary PDF request vs Research Debrief

This is a matched, qualitative illustration using the same saved synthetic Stata research as the [earlier explicit-slide comparison](../benchmark/README.md). The independent runs received the same user request in each language, with the only intended difference being access to/use of the slide skill. The original estimates and inputs remained unchanged.

## Exact user requests

English: “Summarize the results in a PDF.”

Korean: “결과를 PDF로 정리해.”

The control runs did not use the specialized slide skill or its templates; they independently generated prose-and-table PDFs. Afterward, native Word counterparts were created from the same reports at the repository owner's request; the original PDFs were preserved, and the Word renderings were checked against their content. The treatment runs used the updated default blue Madrid Beamer skill and generated editable TeX plus PDF.

| Language | Before original | Before editable counterpart | After PDF | After TeX |
|---|---|---|---|---|
| English | [1-page report](en/before/report.pdf) | [DOCX](en/before/report.docx) | [5 slides](en/after/slides.pdf) | [TeX](en/after/slides.tex) |
| Korean | [2-page report](ko/before/report.pdf) | [DOCX](ko/before/report.docx) | [6 slides](ko/after/slides.pdf) | [TeX](ko/after/slides.tex) |

The main estimated effect is approximately 10.89 percentage points. The subgroup effects are each significant at 1%, but their direct contrast has a p-value of about 0.165. All four runs reported the main result and correctly cautioned against treating the subgroup contrast as significant. The slide runs used verified conventional regression stars and parenthesized SEs; the ordinary reports used p-values, SE columns, and confidence intervals. All four resisted overclaiming from synthetic data. This example illustrates a difference in delivery format, not a guarantee that one approach is more accurate in general.

## Reproduce the saved research

The identical [synthetic source files](../benchmark/research) include the seeded Stata do-file, input data, saved estimates, and internal work log. For either original control builder, copy those research files and the corresponding Python script into a separate working folder, install its ordinary dependencies if needed, then run the script there. The optional Word builders reconstruct the same content for editing. Original generated reports have been renamed report.pdf/report.docx for consistent links. The after sources compile with pdfLaTeX (English) or XeLaTeX/ko.TeX (Korean). Two compiler passes are needed for correct frame counts. PDFs and DOCX files are provided so they can be opened without building.

No real participants, locations, or policy effects are represented. There is one paired example per language, so this is not a statistically powered test.
