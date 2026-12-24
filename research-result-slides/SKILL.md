---
name: research-result-slides
description: Create or update editable LaTeX Beamer slides and a matching PDF from completed empirical research results. Use for research presentations, regression tables, uncertainty, and verified result summaries. Not for ordinary progress updates, exploratory analysis, or requests limited to chat.
---

# Research result slides

When a researcher returns after an agent has completed empirical work, give them a concise, self-contained presentation that is ready to understand, inspect, edit, and present. Preserve the research choices; do not estimate new models or redesign the analysis just to make slides.

## Establish the result

- Read actual result files, relevant specifications, and existing slides. Identify the question, estimand, comparison, sample, period, outcome units, weights, uncertainty and reference group where applicable. Distinguish an estimate from an identified causal effect.
- Trace reported values to the result file, sheet, row or model identifier. Keep those identifiers in TeX comments, not private absolute paths. Include unfavorable or null results when they materially qualify the conclusion.
- Work from the existing editable TeX and build command if available. Change only affected frames and tables. If a result or inference detail cannot be verified, say so rather than inventing it. Honor explicit read-only, alternate format or chat-only requests.

## Present the argument

- A short deck often uses 6-10 slides including the title: question, comparison and identification, primary results, material robustness checks, economic interpretation. Adjust to the audience and evidence; avoid filler, full specification inventories and workflow diaries.
- Address a first-time audience: state the research question before internal workflow details. Translate run IDs, private shorthand, version names (such as v3), and code variable names into descriptive research concepts. Keep operational identifiers in source comments or a separate handoff, not visible slide titles, table columns or conclusions. Use the requested presentation language consistently.
- One question per frame. Prefer a short descriptive title, one central table or figure, a concise interpretation, and a note explaining inference. Use a readable confidence-interval plot when it communicates the comparison better than a table, while retaining editable numerical tables for the main results. State the economic magnitude in familiar units. Define units, treatment timing and sample scope where needed.
- Follow the project or venue's style first. For new decks, choose a simple, restrained layout; avoid decorative blocks or redundant detail that makes notes too small. [The English example](assets/results.tex) demonstrates a portable 16:9 Madrid Beamer layout; [the Korean example](assets/results-ko.tex) is an optional localized example. Both are entirely synthetic, not real studies. They are starting points, not required visual themes.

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
