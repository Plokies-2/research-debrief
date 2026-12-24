# Research Result Slides

![연구 결과를 발표하는 부엉이](banner.png)

[English](README.md)

**자리를 비운 사이 에이전트가 수행한 연구를 발표자료로 받아보세요.**

완료된 실증 연구의 결과와 코드를 바탕으로, 프로젝트를 처음 접하는 청자도 이해할 수 있는 짧은 경제학 발표자료를 만드는 스킬입니다. 직접 수정할 수 있는 LaTeX Beamer 원본과 컴파일된 PDF를 제공합니다.

- 연구 질문 → 식별 전략 → 주요 결과 → 추가 분석 → 경제적 해석의 흐름을 잡습니다.
- 내부 버전명이나 변수명을 발표용 연구 개념으로 바꾸되, 수치의 출처는 TeX 주석에 남깁니다.
- 계수 아래 표준오차, 원래 p값에 근거한 유의성 별표, 비교할 사양 및 표본을 명시합니다.
- 경제적 크기와 해석의 한계를 설명하고, 원래 연구의 추정 결과를 변경하지 않습니다.
- PDF를 컴파일하고 모든 페이지를 시각적으로 검토합니다.

## 스킬 사용 여부 비교

가상의 문자 알림 무작위 배정 연구를 같은 지시로 네 번 발표자료로 만들었습니다.

| 언어 | 스킬 미사용 | 스킬 사용 |
|---|---|---|
| 영어 | [PDF](examples/benchmark/en-control/presentation.pdf) | [PDF](examples/benchmark/en-skill/presentation.pdf) |
| 한국어 | [PDF](examples/benchmark/ko-control/presentation.pdf) | [PDF](examples/benchmark/ko-skill/presentation.pdf) |

네 결과 모두 내부 이름 없이 연구를 설명했습니다. 스킬을 사용한 두 결과에는 유의성 별표, 사양 비교 행, TeX 주석의 원본 수치 추적 정보가 추가되었습니다. 미사용 결과의 신뢰구간 그림도 전달력이 좋았으므로 최종 스킬에는 그림의 활용을 명시했습니다. 한 연구의 결과이므로 일반적인 우월성을 입증한 실험은 아닙니다.

[실험 지시문·연구 코드·결과 및 비교](examples/benchmark/README.md)

## 설치

저장소를 복제한 뒤 내부의 `research-result-slides/` 디렉터리를 사용자 Codex 스킬 폴더(보통 `~/.codex/skills/`)에 복사하세요. 기존 스킬이 있으면 먼저 확인하고, 새 세션에서 사용하세요. 영어 예제는 pdfLaTeX, 한국어 예제는 XeLaTeX와 ko.TeX 및 한글 글꼴이 필요합니다.

예시 지시: "$research-result-slides를 사용해 완료된 연구의 결과를 처음 보는 청자를 위한 경제학 발표자료로 정리해줘. TeX를 직접 수정할 수 있게 하고, 수치를 검증한 뒤 PDF로 컴파일해."

자세한 설치·실행 방법은 [영문 README](README.md)를 참고하세요. MIT License.
