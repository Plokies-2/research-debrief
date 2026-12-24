# Research Debrief

<p align="center">
  <img src="banner.png" alt="The research owl presents results with a pointer" width="480">
</p>

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/Language-English-245B78?style=flat-square" alt="English"></a>
  <a href="README.ko.md"><img src="https://img.shields.io/badge/Language-%ED%95%9C%EA%B5%AD%EC%96%B4-245B78?style=flat-square" alt="한국어"></a>
</p>

<h3 align="center">에이전트가 수행한 연구를 나만의 전용 세미나에서 보고받으세요.</h3>

자리를 비운 동안 에이전트가 연구를 진행하게 두세요. 돌아오면 프로젝트를 처음 접하는 청자도 이해할 수 있는 경제학 발표자료로 연구 결과를 보고받습니다. 직접 고칠 수 있는 TeX 원본과 컴파일된 PDF를 제공하고, 원래 추정 결과는 바꾸지 않습니다.

<p align="center">
  <a href="#사용-전후">Before and after</a> ·
  <a href="#평가">평가</a> ·
  <a href="#특징">작동 방식</a> ·
  <a href="#사용-예시">사용 예시</a> ·
  <a href="#설치">설치</a> ·
  <a href="#문서">문서</a> ·
  <a href="https://github.com/Plokies-2/research-debrief/issues">Issues</a>
</p>

---

## 왜 만들었나

에이전트가 자리를 비운 동안 연구를 끝냈는데도, 긴 글과 여러 데이터 파일, 내부 사양명을 다시 찾아봐야 발표할 수 있다면 연구자는 결국 결과를 정리하는 일을 한 번 더 해야 합니다.

Research Debrief는 이미 끝난 연구를 처음 접하는 사람도 이해할 수 있는 발표자료로 정리합니다. 원본 추정치를 바꾸지 않습니다.

## 사용 전후

같은 가상의 실증 연구 결과를 네 에이전트에게 주고 **"결과를 PDF로 정리해"**라고만 요청했습니다. 한국어와 영어 각각에서 스킬을 적용하지 않은 결과는 서술형 보고서이고, 적용한 결과는 파란색 Beamer 발표자료입니다.

| Before: 일반 PDF 요청 | After: Research Debrief 적용 |
|---|---|
| <img src="examples/pdf-request/ko/before/preview.png" alt="일반 결과보고서" width="300"> | <img src="examples/pdf-request/ko/after/main-table.png" alt="경제학 회귀표 슬라이드" width="480"> |
| 한국어: [PDF](examples/pdf-request/ko/before/report.pdf) · [Word](examples/pdf-request/ko/before/report.docx) | 한국어: [PDF](examples/pdf-request/ko/after/slides.pdf) · [TeX](examples/pdf-request/ko/after/slides.tex) |
| 영어: [PDF](examples/pdf-request/en/before/report.pdf) · [Word](examples/pdf-request/en/before/report.docx) | 영어: [PDF](examples/pdf-request/en/after/slides.pdf) · [TeX](examples/pdf-request/en/after/slides.tex) |

Word 파일은 자연스럽게 생성된 일반 PDF 보고서와 동일한 내용을 옮긴 편집 가능한 사본입니다. 작은 연구라 5~6장으로 나왔지만, 연구 규모에 따라 더 많은 장을 사용할 수 있습니다. 두 조건 모두 수치를 정확히 보고했습니다. 차이는 발표 전달 형식입니다.

## 평가

언어별 하나의 가상 연구에 대해 동일한 지시를 적용했습니다. 네 결과 모두 핵심 추정치와 하위집단 차이의 직접 검정을 올바르게 해석했습니다. 스킬 사용 결과에는 경제학 회귀표의 별표와 괄호 표준오차, 원본 수치 추적 정보가 일관되게 반영되었습니다. 이 비교는 전달 형식의 차이를 보여주는 사례이지 통계적 정확성의 일반적인 우월성을 입증하지는 않습니다.

[비교 실험 지시와 모든 산출물](examples/pdf-request/README.md) · [재현용 가상 연구](examples/benchmark/research)

## 특징

- 연구 질문 → 식별 전략 → 주요 결과 → 추가 분석 → 경제적 해석.
- 내부 버전명이나 변수명은 처음 접하는 청자를 위한 개념으로 바꾸고, 원본 수치 출처는 TeX 주석에 남깁니다.
- 계수 아래 괄호 표준오차, 원래 p값에 기반한 유의성 별표, 추정 사양과 표본을 표시합니다.
- 정석적인 파란 Madrid Beamer 양식으로 정리하되, 프로젝트가 지정한 양식은 우선합니다.
- 연구 규모에 따라 장수를 정하며 고정된 최대 페이지 수를 두지 않습니다. 검증된 수치를 그대로 전달하고 PDF의 모든 페이지를 점검합니다.

## 사용 예시

> 결과를 PDF로 정리해.

> `$research-result-slides`를 사용해 이번 연구의 결과를 경제학 세미나 발표자료로 정리해.

> 연구 결과가 바뀌었으니 기존 슬라이드를 업데이트해. 원래 분석은 그대로 유지해.

## 설치

저장소를 복제한 뒤 내부 `research-result-slides/` 디렉터리를 사용자 Codex 스킬 폴더(보통 `~/.codex/skills/`)에 복사하세요. 기존 스킬이 있으면 먼저 확인하고 새 세션에서 사용하세요. 영어 예제는 pdfLaTeX, 한국어 예제는 XeLaTeX와 ko.TeX 및 한글 글꼴이 필요합니다.

```bash
git clone https://github.com/Plokies-2/research-debrief.git
mkdir -p ~/.codex/skills
cp -R research-debrief/research-result-slides ~/.codex/skills/
```

서술형 보고서나 다른 출력 형식을 분명히 요청한 경우 그 형식을 우선합니다.

## 문서

[영문 README](README.md)에 자세한 설치 방법과 예제가 있습니다. MIT License.
