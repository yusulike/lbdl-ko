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

## 3. 수식·도식 보호 규칙
- **1단계 보수적 보호**: 수식 전용 폰트(`CMMI*`, `CMR*`, `CMSY*`, `CMEX*`, `CMSS*`, `MSBM*`, `STIX*`, `dsrom*`)가 포함된 블록은 `has_inline_math: true`, `allow_replace: false`로 유지해 기호 유실을 방지한다.
- **도식(TikZ) 내부 텍스트**: 긴 설명 구문은 번역 대상에 포함하되, 짧은 약어·변수(`X`, `Y`, `Q`, `K`, `V`, `Linear`, `p=2` 등)는 `allow_replace: false`로 보호한다.
- **Redaction 보호**: `add_redact_annot`는 `fill=False`(투명 배경)를 기본으로 사용하고, `apply_redactions`는 반드시 `images=PDF_REDACT_IMAGE_NONE`, `graphics=PDF_REDACT_LINE_ART_NONE`을 유지한다.

## 4. 빌드 및 QA 검증
- 모든 변경 후 아래 명령으로 빌드 및 QA를 실행해 종료 코드 `0`을 확인한다.
  ```bash
  uv run python src/build_pdf.py \
    --pdf vendor/lbdl.pdf \
    --in translations/*.json \
    --font vendor/NotoSansKR-Regular.otf \
    --font-bold vendor/NotoSansKR-Bold.otf \
    --report dist/build_report.json \
    --out dist/lbdl-ko.pdf

  uv run python src/qa_check.py \
    --orig vendor/lbdl.pdf \
    --built dist/lbdl-ko.pdf \
    --report dist/build_report.json \
    --trans translations/*.json
  ```
- 축소 배율이 `0.62` 미만인 블록이 장당 다수 발생하면 임의로 더 줄이지 말고 해당 페이지 목록을 보고한다.
