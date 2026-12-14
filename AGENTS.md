# AGENTS.md — `lbdl-ko` 에이전트 작업 규칙

## 1. 기본 원칙
- 본 프로젝트는 François Fleuret의 *The Little Book of Deep Learning* (`V1.3–May 12, 2026`, CC BY-NC-SA 4.0)을 189쪽 원본 레이아웃을 유지한 채 한국어 PDF로 빌드한다.
- `vendor/`와 `dist/` 내부 파일은 절대 `git add`하지 않는다.
- 한 번에 1개 장(또는 단일 샤드)씩 작업하고, 각 단계 종료 시 빌드·QA 결과와 변경 파일 목록을 보고한다.

## 2. 번역 및 용어 규칙
- 문체는 간결한 평서체(`~다.`)를 사용한다.
- 용어는 루트 `glossary.yml`을 단일 기준으로 삼는다. 새 핵심 용어가 등장하면 `glossary.yml`에 추가한다.
- 핵심 개념 최초 등장 시 `한글(영문)` 병기를 적용한다(예: `귀납 편향(inductive bias)`).
- 고유 약어·모델명(`ReLU`, `SGD`, `Adam`, `ResNet-50`, `GPT`, `ViT` 등 `glossary.yml`의 `keep_as_is`)은 원형을 유지한다.
- 인용(`[Author et al., YYYY]`), 절 참조(`§ X.Y`), 그림/표 번호(`Figure 1.1` → `그림 1.1`, `Table 3.1` → `표 3.1`)의 번호 체계는 무손실 보존한다.

## 3. 수식·도식·서식 보호 규칙
- **디스플레이 수식·표·회전 축 보호**: 별도 줄 디스플레이 수식, 표 본체(예: 표 3.1), 세로 회전 축 라벨은 `allow_replace: false`로 원본을 유지한다.
- **인라인 수식 본문 한글화 (2단계)**: 본문 문단 안에 짧은 변수(`x_n`, `w*`, `L(w)`, `ℝ^K` 등)만 섞인 경우 `insert_htmlbox`의 `<i>`, `<sub>`, `<sup>` 태그로 자연스럽게 한글화한다.
- **허용 HTML 태그 제한**: `build_pdf.py`는 허용된 태그(`<b>`, `<i>`, `<u>`, `<sub>`, `<sup>`, `<br>`) 외의 HTML(예: `<div style="...">`)을 이스케이프해 그대로 출력하므로, `target`에는 허용 태그만 사용한다.
- **분할 블록 병합 (`\u200b` 패턴)**: 인라인 분수·위첨자 등으로 한 문단이 여러 블록으로 쪼개진 경우, 메인 블록에 전체 한국어 번역을 넣고 나머지 조각 블록은 `allow_replace: true`, `target: "\u200b"`(Zero-Width Space)로 설정해 원문 조각을 지우면서도 `qa_check.py`의 빈 target 검사를 통과시킨다.
- **페이지 경계 인용 보존**: `[Author` / `et al., YYYY]`처럼 페이지 경계에 걸친 인용은 양쪽 페이지의 PDF 링크 재매핑이 깨지지 않도록 영문 인용 조각을 각 페이지 끝/시작 위치에 그대로 유지한다.
- **외부 링크 포함 URL·라이선스 원문 보호**: 공식 URL이나 외부 하이퍼링크가 걸린 법적 라이선스 문구(예: `p9-b4`, `p189-b0`)는 번역 시 `unmapped_links`가 발생하므로 `allow_replace: false`로 원문과 링크를 그대로 유지한다.
- **영문 LLM 프롬프트·CoT 예시 그림 보호**: 영문 언어 모델의 입출력·추론 예시 자체를 보여주는 그림 텍스트(예: 그림 7.1, 그림 8.1)는 번역하지 않고 `allow_replace: false`로 원문을 유지한다.
- **핵심 용어 밑줄 & 참조 링크**:
  - 원문 강조 밑줄은 `redact_rect` 하단 `+2.5pt` 확장 및 `graphics=PDF_REDACT_LINE_ART_REMOVE_IF_COVERED`로 제거하고, 한글 핵심 용어에 `<u>...</u>` 태그로 밑줄을 재현한다.
  - 인용(`[Author et al., YYYY]` 내부 저자+연도)과 본문 내 참조(`§ X.Y`, `그림 X.Y`, `표 X.Y`, `식 X.Y` — 캡션 머리 `표 3.1:` 제외)는 파란색(`#1a45b0`)으로 표시한다.
  - 번역 블록과 겹치는 모든 PDF 내부 링크는 원본 이동 목적지(`page`, `to`)를 그대로 보존한 채, 구두점 제거 및 앞쪽 문맥(`Figure`/`Table`/`Equation`/`Chapter`/`§`) 기반 검색으로 클릭 영역(`from`)을 새 한국어 위치에 재매핑한다.
- **도식(TikZ) 내부 텍스트**: 긴 설명 구문은 번역하되, 짧은 약어·변수(`X`, `Y`, `Q`, `K`, `V`, `Linear`, `p=2` 등)는 `allow_replace: false`로 보호한다.
- **폰트 및 Redaction 보호**: PyMuPDF 글자 깨짐 방지를 위해 반드시 **정적 TrueType(`.ttf`)** 폰트(`vendor/NotoSansKR-Regular.ttf`, `vendor/NotoSansKR-Bold.ttf`)를 사용한다(CID-keyed `.otf` 금지). `add_redact_annot`는 `fill=False`, `apply_redactions`는 `images=PDF_REDACT_IMAGE_NONE`을 유지한다.

## 4. 빌드 및 QA 검증
- 모든 변경 후 아래 명령으로 빌드 및 QA를 실행해 종료 코드 `0`을 확인한다.
  ```bash
  uv run python src/build_pdf.py \
    --pdf vendor/lbdl.pdf \
    --in translations/*.json \
    --font vendor/NotoSansKR-Regular.ttf \
    --font-bold vendor/NotoSansKR-Bold.ttf \
    --report dist/build_report.json \
    --out dist/lbdl-ko.pdf

  uv run python src/qa_check.py \
    --orig vendor/lbdl.pdf \
    --built dist/lbdl-ko.pdf \
    --report dist/build_report.json \
    --trans translations/*.json \
    --render-pages <대표_페이지> \
    --render-dir dist/qa
  ```
- **시각 비교 QA 필수 (이미지 최소화)**: 텍스트 기반 QA(`[PASS]`) 통과만으로 완료를 선언하지 않는다. 최신 빌드 기준으로 생성된 `dist/qa/compare_pXXX.png`(원본 왼쪽 vs 번역본 오른쪽)를 확인하되, 토큰 절감을 위해 장당 대표 1~2쪽만 직접 열고 다수 페이지 점검이 필요할 때는 서브에이전트에 위임해 텍스트 요약만 받는다.
- **링크 무결성 검증 필수**: `dist/build_report.json`의 `unmapped_link_count == 0`과 전체 링크 수 일치(`links=1002/1002`)를 반드시 확인한다(번역 중 참조 번호가 누락되면 `unmapped_links`로 검출됨).
- **1줄 좁은 블록(`low_scale < 0.62` / overflow) 대응**: 1줄 블록에서 한글(영문) 병기 등이 넘칠 경우 영문 병기를 생략하거나 간결하게 축약해 `low_scale >= 0.62`를 유지한다. 축소 배율이 `0.62` 미만인 블록이 장당 다수 발생하면 임의로 더 줄이지 말고 해당 페이지 목록을 보고한다.
