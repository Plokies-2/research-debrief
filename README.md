# Research Result Slides

![Research Result Slides: the research owl presents its findings](banner.png)

[한국어 안내](README.ko.md)

**Come back to a presentation, not a folder of outputs.**

Let your coding agent finish an empirical research task while you are away. When you return, ask for a concise, standalone economics presentation: editable LaTeX Beamer plus a compiled PDF, grounded in the completed work.

The audience should not need to know your project history. Internal names such as `v3` become substantive descriptions; estimates, sample restrictions and uncertainty remain traceable to their original sources. The skill does not choose new specifications or re-estimate results to make a better story.

## What it does

- Organizes the economic question, identification, main estimates, meaningful robustness and interpretation.
- Produces editable regression tables with parenthesized standard errors, verified significance stars, direct contrast tests and visible specification differences.
- Explains effects in meaningful units and states what the evidence cannot establish.
- Compiles and visually checks the output without changing the analysis.

![Editable sample regression table with standard errors and significance stars](preview.png)

## With and without the skill

We gave four independent agents the same synthetic research project and the same presentation request, twice in English and twice in Korean (one with the draft skill and one without it per language). All four understood the research and avoided internal run IDs. The skill runs additionally used conventional regression stars, explicit table-level specification rows and source mappings in TeX comments. The controls produced useful confidence-interval plots, so we retained that option in the refined skill.

| Language | No dedicated skill | With the draft skill |
|---|---|---|
| English | [PDF](examples/benchmark/en-control/presentation.pdf) | [PDF](examples/benchmark/en-skill/presentation.pdf) |
| Korean | [PDF](examples/benchmark/ko-control/presentation.pdf) | [PDF](examples/benchmark/ko-skill/presentation.pdf) |

[See the exact prompt, source files, observed differences, and limitations.](examples/benchmark/README.md) This is one matched example per language, not a claim of general performance superiority.

## Install for Codex

Copy the research-result-slides/ folder into your Codex skills directory (usually ~/.codex/skills/, or $CODEX_HOME/skills/ if configured). For example:

~~~bash
git clone https://github.com/Plokies-2/research-result-slides.git
mkdir -p ~/.codex/skills
cp -R research-result-slides/research-result-slides ~/.codex/skills/
~~~

On Windows PowerShell, after cloning:

~~~powershell
New-Item -ItemType Directory -Force "$HOME\.codex\skills" | Out-Null
Copy-Item -Recurse .\research-result-slides\research-result-slides "$HOME\.codex\skills\"
~~~

If an older copy is already installed, review before replacing it. Start a fresh session if skill discovery has already run.

Example request: "Use $research-result-slides to turn these saved regression results into a short research presentation. Keep the TeX editable, verify the estimates, and compile a PDF."

## Example

The English example builds with a LaTeX installation providing Beamer and booktabs:

~~~bash
cd research-result-slides/research-result-slides/assets
pdflatex -interaction=nonstopmode -halt-on-error results.tex
pdflatex -interaction=nonstopmode -halt-on-error results.tex
~~~

The Korean example uses XeLaTeX, kotex, and Korean fonts. It is optional and keeps the original Korean design. Run xelatex with the same options twice on results-ko.tex. Both examples contain invented figures solely to demonstrate typesetting. The English example's source values are in assets/example-results.csv.

The optional significance helper uses Python's standard library. From the repository root:

~~~bash
python research-result-slides/scripts/significance.py 0.01887 0.00689
python -m unittest discover -s tests
~~~

It converts supplied original p-values; it does not estimate models, compute p-values from rounded coefficients, choose specifications, or guarantee the validity of the underlying research.

MIT License.
