# PRD: The Little Book of Deep Learning 한국어 번역판 PDF 파이프라인 (`lbdl-ko`)

## 1. 프로젝트 개요

- **목적**: François Fleuret의 *The Little Book of Deep Learning* 원본 PDF(`lbdl.pdf`, 총 189쪽, 스마트폰 세로 화면 비율)의 레이아웃·수식·벡터 도식·래스터 이미지를 최대한 유지한 한국어 번역판 PDF(`dist/lbdl-ko.pdf`)를 재현 가능하게 빌드한다.
- **원본 서지 정보**
  - 원제: *The Little Book of Deep Learning*
  - 저자: François Fleuret (University of Geneva, Switzerland)
  - 표지 도식: Fukushima [1980]의 Neocognitron 개략도
  - 판본: `V1.3–May 12, 2026` (서문 작성일: `May 19, 2024`)
  - 공식 원본 URL: https://fleuret.org/public/lbdl.pdf
  - 라이선스: `Creative Commons BY-NC-SA 4.0 International License`
- **라이선스 및 배포 준수 사항**
  - 저자가 서문에서 독자 수 집계를 위해 공식 URL 다운로드를 요청하므로 원본 PDF(`vendor/lbdl.pdf`)는 Git 저장소에 커밋하지 않고 빌드 시 로컬에 내려받아 사용한다.
  - 한국어 번역 파생본은 동일한 `CC BY-NC-SA 4.0` 조건(저작자 표시, 비영리, 동일 조건 변경 허락)을 유지하며, 판권 면(189쪽)과 `README.md`에 원저자·원제·원본 URL·판본(`V1.3–May 12, 2026`)·한국어 번역 사실을 명시한다.
  - 빌드 산출물(`dist/*.pdf`)과 내려받은 폰트·원본(`vendor/*`)은 `.gitignore`로 제외한다.

## 2. 목표와 비목표

### 목표 (In-Scope)
1. 189쪽 전 구간(표지·목차·그림 목록·서문·1~8장·`The Missing Bits`·참고문헌·색인·판권 면)의 텍스트 추출 및 장별 JSON 매핑 완성.
2. `glossary.yml` 기반 용어 일관성 유지 및 수식·기호·인용 번호(`[Author et al., YYYY]`)·절 참조(`§ X.Y`) 무손실 보존.
3. 벡터 도형과 래스터 이미지를 손상시키지 않고 영문 본문·제목·캡션 영역만 한글 서브셋 폰트로 치환해 189쪽 페이지 체계를 유지.
4. 페이지별 렌더링 이미지 점검과 자동 검증 스크립트를 통해 텍스트 누락·박스 넘침·폰트 깨짐(두부 현상)을 검출하고 수정.

### 비목표 (Out-of-Scope)
- 원본 PDF 파일이나 대용량 폰트·결과 PDF를 Git 커밋 히스토리에 포함하지 않는다.
- 상업적 배포용 표지 리디자인이나 원문에 없는 해설·코드 추가는 하지 않는다.
- 참고문헌(167~178쪽)의 영문 논문 제목·학회명·arXiv 식별자는 번역하지 않는다(섹션 제목과 안내 문구만 한국어화).
- SSH 호스트 설정이 별도로 완료되기 전까지 원격 `git push`나 `~/.ssh/id_ed25519` 수정을 시도하지 않는다.

## 3. 실행 환경 및 디렉터리 구조

- **작업 경로**: `/mnt/c/Users/semantic/myWork/lbdl-ko` (WSL2 Ubuntu)
- **런타임 및 의존성**: Python + `uv` (`pyproject.toml`, `uv.lock`), `pymupdf`, `pyyaml`

```text
lbdl-ko/
├── docs/
│   └── PRD.md                 # 본 명세서
├── AGENTS.md                  # 에이전트 번역·보호·검증 규칙
├── glossary.yml               # 영-한 용어집 (단일 기준)
├── README.md                  # CC BY-NC-SA 4.0 고지 및 로컬 빌드 방법
├── .gitignore                 # vendor/, dist/, .venv/ 제외
├── vendor/                    # Git 제외: lbdl.pdf, 한글 정적 TTF/OTF 폰트
├── dist/                      # Git 제외: 파일럿/전권 PDF, build_report.json, 검수용 PNG
├── translations/
│   ├── front.json             # pp. 1–10 (표지, 서지, 목차, 그림 목록, 서문, 1부 표지)
│   ├── ch01.json              # pp. 11–19 (1장 Machine Learning)
│   ├── ch02.json              # pp. 20–24 (2장 Efficient Computation)
│   ├── ch03.json              # pp. 25–58 (3장 Training)
│   ├── ch04.json              # pp. 59–100 (2부 표지, 4장 Model Components)
│   ├── ch05.json              # pp. 101–118 (5장 Architectures)
│   ├── ch06.json              # pp. 119–140 (3부 표지, 6장 Prediction)
│   ├── ch07.json              # pp. 141–148 (7장 Synthesis)
│   ├── ch08.json              # pp. 149–160 (8장 The Compute Schism)
│   ├── missing_bits.json      # pp. 161–166 (The Missing Bits)
│   └── back.json              # pp. 167–189 (참고문헌 헤더, 색인 표제어 병기, 판권 면)
├── src/                       # M0 단계에서 초기 구현
│   ├── extract.py             # 블록/스팬 추출, 수식 판별, 인접 bbox 겹침 검사
│   ├── fill_ch01.py           # 1장 파일럿 번역 주입 스크립트
│   ├── build_pdf.py           # redaction + 한글 폰트 삽입 + 서브셋 저장 + 빌드 리포트 출력
│   └── qa_check.py            # 누락·넘침·폰트·링크·렌더 PNG 점검
└── .github/
    └── workflows/
        └── build.yml          # 스모크 테스트 완료 후 태그 기반 릴리스 빌드로 확장
```

## 4. 데이터 스키마 및 번역 규칙

### 4.1 번역 샤드 JSON 스키마 (`translations/*.json`)

```json
{
  "id": "p12-b3",
  "page": 12,
  "bbox": [36.0, 140.2, 260.5, 238.9],
  "font_size": 9.0,
  "has_inline_math": false,
  "allow_replace": true,
  "source": "원본에서 추출·정규화한 영문 텍스트",
  "target": "용어집을 반영한 자연스러운 한국어 번역문"
}
```

- 블록 번호(`bi`)는 PyMuPDF 버전이나 추출 옵션에 따라 달라질 수 있으므로, 자동 채우기 스크립트는 반드시 `(page, 정규화 source 부분 문자열)` 키로 매칭한다.
- 선택 필드로 `min_font_scale`(기본 `0.58`), `line_height`(줄간격 배수), `align`(`left`/`center`/`right`)을 허용해 좁은 캡션·제목·표 셀을 미세 조정할 수 있게 한다.

### 4.2 텍스트 추출 및 수식·도식 보호 규칙
1. **PDF 추출 노이즈 보정**:
   - 줄 끝 하이픈 분할(`-\s+`)을 병합하되 `hyper-parameter`, `self-attention`, `pre-trained` 같은 복합어 하이픈은 보존한다.
   - 원문의 필기체 손실 기호(`\mathcal{L}`)가 PDF 텍스트 레이어에서 `Z` 또는 `ℒ`로 추출되는 구간(예: 12, 14, 15, 25, 27, 35~37, 138쪽)은 번역문에서 문맥에 맞게 `L(w)` 또는 원문 수식 영역 유지로 처리한다.
2. **인라인 수식 혼합 블록(`has_inline_math: true`) 처리**:
   - 1단계(기본): 수식 전용 폰트 스팬을 포함한 블록은 `allow_replace: false`로 보호해 기호 유실을 막는다.
   - 2단계(고도화): `src/extract.py`와 `src/build_pdf.py`를 확장해, 디스플레이 수식 블록(예: 식 1.1, 3.1~3.2, 4.1~4.2, 6.1~6.2, 7.1)은 원본 그대로 유지하고, 일반 산문 안에 짧은 변수(`x`, `y`, `w`, `Q`, `K`, `V`)만 섞인 문단은 유니코드/ASCII 표기(`x_n`, `w*`, `ŷ`, `L(w)`, `ℝ^K`)로 깔끔하게 치환하거나 수식 스팬 좌표를 보존한 채 전후 텍스트를 배치한다. 영문 산문이 방치된 채 남는 페이지를 최소화하는 것이 목표다.
3. **도식·배경·링크 보호 규칙**:
   - `add_redact_annot` 호출 시 표 헤더·음영 박스·도식 배경이 흰색으로 덮이지 않도록 **투명 배경(`fill=False`)**을 기본값으로 사용한다.
   - `apply_redactions` 호출 시 반드시 `images=pymupdf.PDF_REDACT_IMAGE_NONE` 및 `graphics=pymupdf.PDF_REDACT_LINE_ART_NONE`을 유지해 선·화살표·박스·음영·래스터 이미지를 보존한다.
   - `src/extract.py`는 `allow_replace: true` 블록의 `bbox`가 인접한 보호 대상(수식·도식 라벨) 스팬의 `bbox`와 교차하는지 검사해, redaction 시 의도치 않은 삭제가 발생하지 않도록 방지한다.
   - 61~62쪽의 다이어그램 규칙(학습 파라미터는 진한 음영, 기본값이 아닌 하이퍼파라미터는 오른쪽 파란색 표기, 반복 구간은 점선 외곽선, 출력 차원은 오른쪽 표기)과 도식 내부 짧은 변수 라벨(`X`, `Y`, `Q`, `K`, `V`, `W`, `H`, `D`, `p=2`, `s=2`, `d=2`)은 건드리지 않는다.
   - 목차·절 참조(`§ X.Y`)·참고문헌 등 PDF 내부 하이퍼링크 annotation이 redaction 이후에도 유지되는지 M0 파일럿에서 검증한다.
4. **번역 문체 및 용어 기준**:
   - 본문은 간결한 평서체(`~다.`)를 사용하고, `glossary.yml`에 등록된 용어를 전 장에서 일관되게 쓴다.
   - 최초 등장 시 핵심 개념은 한글과 영문을 병기(예: `귀납 편향(inductive bias)`, `수용장(receptive field)`)하고, `softargmax`, `ReLU`, `Leaky ReLU`, `GELU`, `Tanh`, `BPE`, `Adam`, `SGD`, `DDP`, `FSDP`, `ResNet-50`, `GPT`, `ViT`, `SSD`, `CLIP`, `DQN`, `RLHF`, `RAG`, `LoRA`, `QLoRA`, `RNN`, `LSTM`, `GRU`, `VAE`, `GAN`, `GNN` 등 고유 약어·모델명은 원형을 유지한다.
   - 표 3.1(54쪽)의 데이터셋 이름(`ImageNet`, `Cityscape`, `LAION-5B`, `WMT-18-de-en`, `The Pile`, `OSCAR`)과 수치(`1.2M`, `150Gb` 등)는 원형대로 두고 열 제목과 캡션만 번역한다.
   - 색인(179~188쪽)은 189쪽 페이지 체계를 유지하므로 쪽수 번호는 그대로 두고, 영문 표제어 옆에 한글 대응어를 병기(예: `overfitting (과대적합), 17, 48`)하는 방식을 기본으로 한다.

### 4.3 폰트 임베딩 요구사항
- PyMuPDF 서브셋 임베딩 시 가변 폰트(Variable Font)의 굵기 렌더링 이상을 방지하기 위해, **정적(Static) Regular/Bold TTF 또는 OTF 폰트**(예: `vendor/NotoSansKR-Regular.ttf`, `vendor/NotoSansKR-Bold.ttf`)를 기본으로 사용한다.
- `src/build_pdf.py`는 본문용(`--font`)과 제목/강조용(`--font-bold`, 미지정 시 `--font` 폴백)을 구분해 삽입하며, 1장 파일럿에서 굵기·글리프 누락(`□`) 여부를 우선 확인한다.
- `ŷ`, `μ`, `η`, `∇`, `∈`, `ℝ`, `×`, `·`, `–`, `—`, `§`, `∅`, `ϵ`, `γ`, `τ`, `θ`, `σ`, `λ`, `ℓ` 등 본문 인라인 기호가 선택한 한글 폰트에 없을 경우 기호 폴백 폰트 또는 대체 표기를 적용한다.

## 5. 단계별 실행 계획 (Milestones)

| 단계 | 대상 범위 | 주요 작업 | 완료 조건 |
| :--- | :--- | :--- | :--- |
| **M0. 파일럿 검증** | `ch01.json` (pp. 11–19) | `vendor/lbdl.pdf` 판본·내장 폰트 목록 확인, `extract.py`/`build_pdf.py`/`qa_check.py` 초기 구현, 인라인 수식·링크 보존·정적 폰트 검증 | 11~19쪽 전 산문 한글 치환, 넘침/겹침/글리프 깨짐 0건 |
| **M1. 1부 기초** | `ch02.json`–`ch03.json` (pp. 20–58) | 2~3장 추출·번역, 용어집 갱신, 수식 3.1~3.2 및 표 3.1 레이아웃 점검 | 빌드 성공 및 PNG 샘플 검수 통과 |
| **M2. 2부 심층 모델** | `ch04.json`–`ch05.json` (pp. 59–118) | 4~5장 추출·번역, 아키텍처 도식 내부 라벨 오탐 차단 | 도식 박스/화살표 손상 0건, 캡션 정렬 정상 |
| **M3. 3부 응용** | `ch06.json`–`ch08.json` (pp. 119–160) | 6~8장 추출·번역, 검출 예시(126쪽)·확산(146쪽)·양자화 그래프(154쪽) 보존 확인 | 래스터 이미지 손상 0건, 수식 6.1~6.2·7.1 보존 |
| **M4. 부속물 및 통합** | `missing_bits.json`, `front.json`, `back.json` (pp. 1–10, 161–189) | 목차·그림 목록·서문·`The Missing Bits`·색인 한글 병기·판권 면 라이선스 고지 완성 | 전 189쪽 통합 빌드(`dist/lbdl-ko.pdf`) 및 QA 통과 |
| **M5. 배포 자동화** | `.github/workflows/build.yml`, `README.md` | 태그(`v*-ko.*`) 푸시 시 원본 다운로드·폰트 준비·빌드·Release 업로드 워크플로 정비 | 사용자 SSH/HTTPS 인증 정리 후 푸시 및 릴리스 검증 |

## 6. 품질 보증(QA) 및 완료 기준

`src/qa_check.py`는 아래 항목을 자동 검사하고 실패 시 종료 코드 `1`을 반환해야 한다.

1. **페이지 수 일치**: 출력 PDF 페이지 수가 원본과 동일하게 `189`쪽일 것.
2. **텍스트 박스 넘침 제로 및 빌드 리포트 연동**: `src/build_pdf.py`는 빌드 결과(넘침 `rem < 0` 목록, 축소 배율 `font_scale < 0.62` 목록, 미치환 블록 통계)를 `dist/build_report.json`으로 출력하고, `src/qa_check.py`가 이를 읽어 `rem < 0` 항목이 0건인지 검증한다(발생 시 `bbox` 하단 여유 공간 확장 또는 `min_font_scale` 조정 리포트 출력).
3. **용어집 및 미번역 점검**: `glossary.yml` 필수 용어 매칭률 확인, `allow_replace: true` 항목 중 `target`이 비어 있는 항목 0건.
4. **유니코드 결함 및 내부 링크 점검**: 출력 텍스트 추출 결과에 대체 문자(`\ufffd`)나 미지원 글리프가 없을 것, 원본 대비 PDF 내부 하이퍼링크 annotation 수가 손실되지 않았을 것.
5. **시각 회귀 검수**: 각 장 대표 페이지(표지 1~3쪽, 목차 4~5쪽, 수식·곡선 14쪽, 표 54쪽, 도식 규칙 61~62쪽, 어텐션 91~95쪽, ResNet/Transformer 108~117쪽, 검출 이미지 126쪽, 판권 면 189쪽)를 `pymupdf`로 150 DPI PNG로 렌더링해 `dist/qa/`에 저장하고 글자 겹침·여백·굵기를 확인한다.

```bash
# 기본 빌드 및 QA 실행 명령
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
  --trans translations/*.json
```

## 7. 에이전트 작업 가드레일

- 한 번에 1개 장(또는 M0·M4의 단일 샤드)씩 작업하고, 각 단계가 끝날 때마다 빌드·QA 결과와 수정한 파일 목록을 보고한다.
- `vendor/`와 `dist/` 내부 파일을 `git add`하지 않는다.
- 기존 `src/extract.py`나 `src/build_pdf.py`의 CLI 인자(`--pdf`, `--in`, `--font`, `--out`)는 하위 호환성을 유지한다.
- 좁은 판형 때문에 한글 폰트 축소 배율이 `0.62` 미만으로 내려가는 페이지가 장당 다수 발생하면, 임의로 더 줄이지 말고 해당 페이지 목록과 원인을 보고해 `bbox` 병합(인접 줄 블록 통합) 여부를 결정한다.