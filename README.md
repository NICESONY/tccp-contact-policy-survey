# TCCP · 도구 중심 접촉 정책 관련 연구 50편

[**종합 리뷰 웹페이지**](https://nicesony.github.io/tccp-contact-policy-survey/) · [**50편 목록**](https://nicesony.github.io/tccp-contact-policy-survey/papers.html)

2026-12-03 조사. 도구를 다르게 잡을 때 기술을 전이하기 위한 좌표 표현, wrench 기준점, 접촉 제어, 시연 label, 촉각·force feedback, 파지 안정성을 비교한다.

## 포함 자료

- 종합 평론과 후속 실험 제안.
- 50편의 방법·실험·한계·TCCP 관련성, 실제 독해 위치.
- 공식 PDF 링크, [BibTeX 50편](docs/references50.bib), [통합 서지](docs/library.json).
- [TCCP 원자료 검증](docs/tccp.html): 확보한 공식 초록과 미확인 항목 구분.

조사 과정에서 PDF 50개(755쪽)를 확보했으며 방법·평가·제한점을 선별 독해했다. 전 페이지 정독이나 코드·실험 재현을 뜻하지 않는다. TCCP 자체는 초록만 확보했으므로 50편 PDF 집계에서 제외했다. 원문의 실험 보고와 조사자의 판단·제안을 구분한다.

PDF는 저자·기관·arXiv의 공식 제공처로 연결한다. 원문 사본과 추출 텍스트, 개인 Q&A 및 로컬 작업 로그는 별도 로컬 아카이브에 있다.

## 문서 양식과 배포

[IROS 기준 페이지](https://gisbi-kim.github.io/iros2026-explorer/output/iros2026_vlm_vla_landscape_review.html)의 문서 골격·CSS를 재사용했다. 평론 문장은 원본에서 가져오지 않았다. `template/source.json`에 출처와 hash가 있다.

GitHub Pages는 `main` branch의 `docs/`에서 정적 HTML을 배포한다. JavaScript나 별도 build는 필요하지 않다. `docs/index.html`이 시작 페이지다. `scripts/validate_public.py`는 내부 링크·50편 구조·IROS 양식·공개 파일 범위를 검사한다.
