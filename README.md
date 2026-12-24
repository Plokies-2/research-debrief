# Research Debrief

<p align="center">
  <img src="assets/research-owl.png" alt="The research owl presents results with a pointer" width="480">
</p>

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/Language-English-245B78?style=flat-square" alt="English"></a>
  <a href="README.ko.md"><img src="https://img.shields.io/badge/Language-%ED%95%9C%EA%B5%AD%EC%96%B4-245B78?style=flat-square" alt="한국어"></a>
</p>

<h3 align="center">Your agent’s research, presented in your own private seminar.</h3>

<p align="center">
  Let your agent run the analysis while you are away.<br>
  Return to a research briefing in editable LaTeX Beamer slides and a PDF.
</p>

<p align="center">
  <a href="#see-the-difference">Before and after</a> ·
  <a href="#evaluation">Evaluation</a> ·
  <a href="#what-it-does">How it works</a> ·
  <a href="#try-it">Example requests</a> ·
  <a href="#install">Install</a> ·
  <a href="#documentation">Docs</a> ·
  <a href="https://github.com/Plokies-2/research-debrief/issues">Issues</a>
</p>

---

## Why

Your agent has been working while you were away. When you come back, the analysis is done, but you have to work through a dense report, scattered outputs, and internal model names before you can explain what it found.

Research Debrief lets your agent brief you on that completed work in your own private seminar, with slides you can read and revise. It stays grounded in the saved estimates and does not change the analysis.

## See the difference

We gave independent agents the same completed synthetic research and the same simple request: **"Summarize the results in a PDF."** The ordinary agent produced a written report. With Research Debrief, the agent produced economics-style slides and editable TeX. We repeated the comparison in Korean.

| Before: ordinary PDF request | After: same request with Research Debrief |
|---|---|
| <img src="examples/english/before/preview.png" alt="English prose report" width="300"> | <img src="examples/english/after/main-table.png" alt="Economics-style Beamer regression table" width="480"> |
| English: [PDF](examples/english/before/report.pdf) | English: [PDF](examples/english/after/slides.pdf) · [TeX](examples/english/after/slides.tex) |
| Korean: [PDF](examples/korean/before/report.pdf) | Korean: [PDF](examples/korean/after/slides.pdf) · [TeX](examples/korean/after/slides.tex) |

Both presentations and reports accurately convey the hypothetical results; the difference is how they communicate them. The slide counts (five and six) reflect this small study, not a page limit.

## Evaluation

We compared one matched synthetic project per language, with and without the skill. All four outputs reported the main estimate correctly and distinguished the direct subgroup contrast from the two separate significant estimates. The skill runs used conventional starred regression tables and preserved the underlying source references in TeX. This is evidence of a difference in delivery format, not a general claim of superior statistical accuracy.

[Exact request, evaluation and all source artifacts](examples/README.md) · [Reproducible synthetic research](examples/research)

## What it does

- Tells the research story for a first-time audience: question, identification, main results, meaningful robustness, and economic interpretation.
- Translates internal IDs such as `v3` and code variable names into clear economic concepts, preserving traceability in TeX comments.
- Formats editable regression tables with parenthesized standard errors, verified significance stars, and visible specification differences.
- Uses the familiar blue Madrid Beamer theme, unless the project specifies another template. Lets the research scope determine the number of slides.
- Checks numerical results against saved evidence, compiles the TeX, and inspects the PDF without changing the underlying analysis.

## Try it

> Summarize the results in a PDF.

> Use `$research-result-slides` to prepare an economics seminar presentation from these estimates.

> Update the existing slides to reflect the new estimates, preserving the original analysis.

## Install

Research Debrief is a single standard Agent Skill, not an MCP server or a separate plugin for each platform. Download the [latest skill ZIP](https://github.com/Plokies-2/research-debrief/releases/latest), extract it, and open a terminal in the folder containing `research-result-slides/`. Alternatively:

```bash
git clone https://github.com/Plokies-2/research-debrief.git
cd research-debrief
```

Install for your agent (expand one section). If a copy already exists, review it before replacing it.

<details>
<summary><strong>Codex</strong></summary>

macOS / Linux:

```bash
mkdir -p ~/.agents/skills
cp -R research-result-slides ~/.agents/skills/
```

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse .\research-result-slides "$HOME\.agents\skills\"
```

For project-only installation, use .agents/skills/ in the project root. If an older Codex installation uses ~/.codex/skills/, use that existing location instead; avoid duplicate copies.

In a fresh session, invoke `$research-result-slides` or ask to summarize saved research results in a PDF. [Official skill documentation](https://developers.openai.com/plugins/concepts/skills)

</details>

<details>
<summary><strong>Claude Code</strong></summary>

macOS / Linux:

```bash
mkdir -p ~/.claude/skills
cp -R research-result-slides ~/.claude/skills/
```

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse .\research-result-slides "$HOME\.claude\skills\"
```

For project-only installation, copy into .claude/skills/ at the project root. Claude web and Cowork require account or project skill registration separately.

In a fresh session, invoke `/research-result-slides` or ask to summarize saved research results in a PDF. [Official skill documentation](https://code.claude.com/docs/en/skills)

</details>

<details>
<summary><strong>Google Antigravity</strong></summary>

macOS / Linux:

```bash
mkdir -p ~/.gemini/config/skills
cp -R research-result-slides ~/.gemini/config/skills/
```

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\.gemini\config\skills" | Out-Null
Copy-Item -Recurse .\research-result-slides "$HOME\.gemini\config\skills\"
```

This path is shared by the App, CLI and IDE. For project-only installation, use .agents/skills/. Avoid a duplicate if you already installed the same skill in a shared discovery location.

In a fresh session, invoke `/research-result-slides` or ask to summarize saved research results in a PDF. [Official skill documentation](https://antigravity.google/docs/skills/)

</details>

Installation locations follow each agent’s documented Agent Skills format. The included slide comparisons were generated with Codex; Claude Code and Antigravity model behavior has not been benchmarked.

LaTeX is required to compile PDFs. The default English template uses pdfLaTeX; the Korean template uses XeLaTeX, ko.TeX, and a Korean font. Python 3 is optional for the significance helper. Explicit requests for prose or another output format take precedence.

## Documentation

The English example builds with a LaTeX installation providing Beamer and booktabs:

~~~bash
cd research-result-slides/assets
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
