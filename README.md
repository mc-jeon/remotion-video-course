# 말로 만들고 말로 고치는 영상 — Claude Code × Remotion 바이브코딩 실습 교안

- 교안: https://mc-jeon.github.io/remotion-video-course/
- 같은 내용 Cloudflare: https://remotion-video-course.edunfuture.workers.dev/ (`bash _src/deploy_cloudflare.sh`)
- 대상: 비개발자 직장인 · 3시간 30분 · 설치 없이 브라우저(claude.ai/code)로 실습
- 기준일: 2026-12-08 (claude.ai/code 실제 화면으로 리허설)

## 구성
| 탭 | 내용 |
|---|---|
| 개요 | 과정 안내, 시간표, 준비물, 실습 사진 |
| 준비 | claude.ai/code 새 세션 열기 |
| 1교시 | 영상은 그림 묶음(프레임), 영상 생성 vs 코드, Remotion·라이선스 |
| 2교시 | 지시문 하나로 5초 로고 인트로 mp4 |
| 3교시 | 같은 세션에서 글자·색·움직임·프레임 구간만 고치기 |
| 4교시 | 제품 사진 2장으로 20초 세로 홍보영상 |
| 5교시 | 막연한 지시 vs 구체적인 지시, 3개 모델 시연, 지시문 틀, 마무리 |
| 부록 | 오류표, 세션 관리, 개인정보, 용어, 강사용 |

## 폴더
- `index.html` 배포용 단일 파일(화면 이미지 내장)
- `practice/` 실습 사진 2장, 지시문 .txt
- `화면/원본` 리허설 캡처(계정·다른 세션 이름 가림), `화면/단계` 잘라낸 캡처
- `_src/make_lesson.py` 교안 생성기 → `python _src/make_lesson.py`
- `_src/make_og.py` 미리보기 이미지 → `og-image.jpg`

## 출처
- 내용: CONNECT AI LAB 「바이브코딩으로 영상 만들기」(2026.10.09)를 바탕으로 재구성
- Remotion: https://github.com/remotion-dev/remotion (회사 라이선스 조건 확인)
- 사진: Pexels 7568489(catscoming), Unsplash VgsizSk7py0(Olga Petnyunene) — 무료 사용 라이선스
- 「달빛 베이커리」는 실습용 가상 브랜드입니다.
