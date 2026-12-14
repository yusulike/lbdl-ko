# Handoff — `lbdl-ko`

- **Updated**: 2026-12-14
- **Branch / Commit**: `main` @ `2bebd50`
- **Status**: Working tree clean (`vendor/`, `dist/` gitignored)

## 1. 완료 현황
- **M0 (완료)**: 파이프라인(`src/fetch_assets.py`, `src/extract.py`, `src/build_pdf.py`, `src/qa_check.py`), `glossary.yml`, `AGENTS.md`, 1장(`translations/ch01.json`, pp. 11–19)
- **M1 (완료)**: 2장(`translations/ch02.json`, pp. 20–24), 3장(`translations/ch03.json`, pp. 25–58)
- **M2 (완료)**: 4장(`translations/ch04.json`, pp. 59–100), 5장(`translations/ch05.json`, pp. 101–118) 완료
- **M3 (완료)**: 6장(`translations/ch06.json`, pp. 119–140), 7장(`translations/ch07.json`, pp. 141–148), 8장(`translations/ch08.json`, pp. 149–160) 완료
- **M4 (완료)**: `missing_bits`(`translations/missing_bits.json`, pp. 161–166), `front`(`translations/front.json`, pp. 1–10), `back`(`translations/back.json`, pp. 167–189) 완료 — **전 권 189쪽 번역 완료**
- **M5 (완료)**: CI/Release 워크플로(`.github/workflows/build.yml`), `README.md` 작성 완료
- **최신 빌드/QA 결과**:
  - `Built dist/lbdl-ko.pdf (189 pages): replaced=607, overflows=0, low_scale(<0.62)=0, unmapped_links=0`
  - `QA summary: pages=189, replaced=607, overflows=0, low_scale(<0.62)=0, unmapped_links=0, links=1002/1002` (`[PASS]`)

## 2. 다음 작업 순서
- 모든 마일스톤(M0–M5) 완료. 필요 시 GitHub 태그(`git tag v1.3-ko.1 && git push --tags`)로 첫 릴리스 배포 가능.

## 3. 핵심 작업 규칙 및 합의 사항
- 상세 규칙은 `AGENTS.md` 준수.
- **시각 QA 이미지 최소화**: 토큰 절감을 위해 장당 대표 1~2쪽만 직접 확인하거나, 여러 페이지 점검 시 서브에이전트에 위임해 텍스트 요약만 받는다.
- **링크 무결성**: `unmapped_link_count == 0`, `links=1002/1002` 필수 확인.
- **절대 금지**: `vendor/`, `dist/` 파일은 `git add` 금지.
