---
name: research-result-slides
description: Create or update editable LaTeX Beamer slides and a matching PDF from completed empirical research results. Use for research presentations and requests such as "presentation slides", "slides", "Beamer", "발표 슬라이드", "슬라이드", "발표자료", "연구 발표자료", "Summarize the results in a PDF", or "결과를 PDF로 정리해" when the context is empirical research. Not for unrelated slides, ordinary progress updates, exploratory analysis, explicit prose reports, or requests limited to chat.
---

# Research result slides

When a researcher returns after an agent has completed empirical work, give them a concise, self-contained presentation that is ready to understand, inspect, edit, and present. Preserve the research choices; do not estimate new models or redesign the analysis just to make slides.

## Establish the result

- Read actual result files, relevant specifications, and existing slides. Identify the question, estimand, comparison, sample, period, outcome units, weights, uncertainty and reference group where applicable. Distinguish an estimate from an identified causal effect.
- Trace reported values to the result file, sheet, row or model identifier. Keep those identifiers in TeX comments, not private absolute paths. Include unfavorable or null results when they materially qualify the conclusion.
- Work from the existing editable TeX and build command if available. Change only affected frames and tables. If a result or inference detail cannot be verified, say so rather than inventing it. Honor explicit read-only, alternate format or chat-only requests.

## Present the argument

- Organize the deck around the research question, comparison and identification, primary results, material robustness checks, and economic interpretation. Match the number of frames to the actual scope: a small analysis may need only a handful of slides; a large project with several research questions or result families may need substantially more. Do not impose a fixed page limit. Split complex evidence across legible frames, use appendices for supporting specifications, and avoid filler, full specification inventories and workflow diaries unless relevant.
- Address a first-time audience: state the research question before internal workflow details. When helpful, introduce why it matters and the main answer early; explain the contribution only when supported by the saved work. Translate run IDs, private shorthand, version names (such as v3), and code variable names into descriptive research concepts. Keep operational identifiers in source comments or a separate handoff, not visible slide titles, table columns or conclusions. Use the requested presentation language consistently.
- One question per frame. Prefer a short descriptive title that conveys the key finding where appropriate, one central table or figure, a concise interpretation, and a note explaining inference. For identification-sensitive work, consider explaining the key identifying assumptions and material threats, distinguishing assumptions from checks actually performed; a simple design or timing diagram can help. Use a readable confidence-interval plot when it communicates the comparison better than a table, while retaining editable numerical tables for the main results. State the economic magnitude in familiar units. Define units, treatment timing and sample scope where needed.
- Follow a supplied project or venue template first. Otherwise use the classic blue Madrid Beamer layout used in economics seminars: 16:9, white body, standard blue title and footer bars, plain tables, triangular bullets, no gradients, shadows, decorative panels, photos or background art. Use [the English template](assets/results.tex) or [the Korean template](assets/results-ko.tex) for the color and layout. They are synthetic examples, not real studies; adapt their contents and number of frames, not their default visual style. Keep notes large enough to read.

## Report results correctly

- Keep tables editable with booktabs and tabular or the project's existing numerical fragments. Put coefficients and contrasts above parenthesized standard errors, with clearly identified columns, units, sample sizes, fixed effects and design choices that distinguish specifications.
- Use original unrounded p-values, for the estimates actually reported. Default two-sided thresholds: p < .01 (***), p < .05 (**), p < .10 (*); equality does not meet that threshold. Follow different documented conventions when applicable. State uncertainty method, clustering unit if applicable, and significance convention.
- A contrast needs its own test (including covariance when relevant). Never infer its significance from stars on separate coefficients. Preserve the original degrees of freedom, cluster/robust/bootstrap or other inference method, and multiplicity adjustment. Label unadjusted exploratory comparisons.
- Do not put stars on descriptive means, sample counts, standard errors or confidence intervals. Recover missing p-values only from the original test and sufficient unrounded information; do not guess from rounded table entries. Distinguish untested/unavailable from verified non-significance.
- The [significance helper](scripts/significance.py) converts original numeric p-values to default TeX markers. From this skill's folder run python scripts/significance.py 0.01887 0.00689. Use with the example's sig macro, reserving room for stars. Rescaling a coefficient and its standard error together does not change the p-value.
- Preserve the statistical producer/presentation boundary. Never hand-edit generated statistical values or rerun estimation for formatting alone. Keep unique captions, headers and notes directly editable rather than hiding them behind single-use aliases.

## Verify and deliver

- Cross-check each changed frame against saved results: coefficients, standard errors, signs, units, n, p-values, stars, labels and interpretation. Check confidence intervals or figure points against the source when reported. If evidence is missing, hold the affected claim and explain the gap.
- Compile with the project toolchain. The portable example uses pdfLaTeX; the Korean example uses XeLaTeX and kotex. Run enough passes for references and pagination to settle.
- Inspect each changed rendered page for text readability (including notes at presentation size), clipped stars, table overlap, footnotes and footer collision. Check the log for meaningful warnings. Split crowded frames instead of shrinking beyond legibility. A successful compile does not establish correctness of statistical results.
- Deliver editable TeX and same-name PDF, noting findings and limitations, including unverified results. Keep temporary files out of the deliverable and do not replace original source unless requested.
