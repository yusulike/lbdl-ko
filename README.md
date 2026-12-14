# lbdl-ko — *The Little Book of Deep Learning* 한국어판

François Fleuret의 [The Little Book of Deep Learning](https://fleuret.org/public/lbdl.pdf) (`V1.3–May 12, 2026`)을 원본 189쪽 레이아웃·도식·수식·PDF 하이퍼링크를 그대로 유지한 채 한국어 PDF로 빌드하는 프로젝트입니다.

## 주요 특징
- **전 권 189쪽 완역**: 표지·목차·서문·본문 1–8장·다루지 못한 주제들·참고문헌/색인 제목까지 총 **607개 블록** 번역 완료
- **레이아웃·수식·도식 무손실 보존**: PyMuPDF Redaction(`fill=False`, 이미지 보존) + 정적 TrueType(`NotoSansKR`) 기반 렌더링
- **PDF 링크 100% 보존**: 목차·그림 목차·절 참조(`§ X.Y`)·인용(`[Author et al., YYYY]`)·외부 링크 등 **1,002 / 1,002개 링크** 무손실 재매핑
- **자동 QA 검증**: `overflows=0`, `low_scale(<0.62)=0`, `unmapped_links=0` 통과 시에만 빌드 성공

## 빠른 시작 (로컬 빌드)

[uv](https://docs.astral.sh/uv/)가 설치되어 있어야 합니다.

```bash
# 1. 의존성 설치
uv sync

# 2. 원본 PDF(lbdl.pdf) 및 정적 Noto Sans KR 폰트 다운로드 (vendor/에 저장, gitignored)
uv run python src/fetch_assets.py

# 3. 한국어 PDF 빌드 (dist/lbdl-ko.pdf 생성)
uv run python src/build_pdf.py \
  --pdf vendor/lbdl.pdf \
  --in translations/*.json \
  --font vendor/NotoSansKR-Regular.ttf \
  --font-bold vendor/NotoSansKR-Bold.ttf \
  --report dist/build_report.json \
  --out dist/lbdl-ko.pdf

# 4. 자동 QA 검증 (선택적으로 --render-pages 1,11,101 --render-dir dist/qa 추가 가능)
uv run python src/qa_check.py \
  --orig vendor/lbdl.pdf \
  --built dist/lbdl-ko.pdf \
  --report dist/build_report.json \
  --trans translations/*.json
```

## 프로젝트 구조
- `src/` — 에셋 다운로드(`fetch_assets.py`), 블록 추출(`extract.py`), PDF 빌드(`build_pdf.py`), QA 검증(`qa_check.py`), 장별 번역 스크립트(`fill_*.py`)
- `translations/` — 장별/섹션별 번역 JSON (`front.json`, `ch01.json`–`ch08.json`, `missing_bits.json`, `back.json`)
- `glossary.yml` — 프로젝트 단일 용어집 (번역어 및 `keep_as_is` 원형 유지 목록)
- `AGENTS.md` — 번역·수식 보호·빌드·QA 규칙
- `.github/workflows/build.yml` — GitHub Actions 자동 빌드·QA·릴리스 파이프라인

## 라이선스 및 저작권
- 원저작물: François Fleuret, *The Little Book of Deep Learning* ([공식 PDF](https://fleuret.org/public/lbdl.pdf))
- 본 한국어 번역 및 빌드 결과물은 원저작물과 동일한 **Creative Commons BY-NC-SA 4.0 International License**를 따릅니다.
- 원본 PDF(`vendor/`)와 빌드 산출물(`dist/`)은 저장소에 포함하지 않으며, 빌드 시 공식 배포처에서 직접 내려받습니다.
