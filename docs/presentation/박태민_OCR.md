# 발표 자료 — 1번 OCR·입력 (박태민)

> 발표 PPT에 필요한 부분만 골라 쓰시면 됩니다. 자세한 실험 기록은 [`docs/ocr_experiment.md`](../ocr_experiment.md)

## 1. 한 줄 설명

**채팅 캡처 이미지 → `판매자: … / 구매자: …` 대화 텍스트**로 바꿔서, 기존 텍스트 분석(`analyze()`)에 그대로 넣을 수 있게 만듦

```
캡처 업로드 → recognizeChat(file) → 입력창에 대화 채움 → 사용자가 확인·수정 → [분석하기]
              (브라우저 안에서 OCR,                       (6번 화면)
               이미지는 서버로 안 보냄)
```

## 2. OCR 방식 결정: EasyOCR vs Tesseract.js

| 항목 | EasyOCR (서버) | Tesseract.js (브라우저) |
|---|---|---|
| 실행 위치 | 서버 | **사용자 브라우저** |
| 메모리 | 최대 약 880MB | 서버 부담 없음 |
| 처음 받는 크기 | 모델 95MB + PyTorch 약 560MB | 언어 데이터 약 4.5MB (한 번 받으면 저장) |
| Render 무료 플랜 (512MB) | **불가** → 유료 플랜 필요 | **가능** |
| 가짜 캡처 글자 정확도 | 약 96% | 약 99% (흑백 전처리 후) |
| 개인정보 | 캡처가 서버로 감 | **캡처가 서버로 안 감** |

→ **무료 서버로 배포 가능 + 정확도도 더 높음 + 개인정보 보호** → Tesseract.js로 결정

## 3. 구현 핵심 (`frontend/ocr.js`)

1. **앱마다 다른 말풍선 색 → 전처리 3가지 중 한글이 가장 많이 읽힌 쪽 선택**
   - 원본 (당근 주황), 검은 글자만 남기기 (카톡 노랑), 흰 글자만 남기기 (다크 모드)
2. **단어 위치로 말풍선 묶기** → 위아래로 가깝고 가로로 겹치면 같은 말풍선
3. **화자 구분**: 말풍선이 화면 왼쪽에 붙어 있으면 판매자, 오른쪽이면 구매자
4. **잡음 지우기**: 위쪽 상품 정보, 아래쪽 입력창·안내 버튼, 시간(`오후 5:19`), 프로필 사진

```js
// [수업 적용] 3강 함수 지향 전략 — 전처리 방식마다 함수 하나
const PREPROCESS = Object.freeze({
  "원본": canvas => canvas,
  "검은 글자": canvas => toBlackWhite(canvas, (r, g, b) => 0.299 * r + 0.587 * g + 0.114 * b < OCR_LAYOUT.THRESHOLD),
  "흰 글자": canvas => toBlackWhite(canvas, (r, g, b) => Math.min(r, g, b) > OCR_LAYOUT.WHITE_TEXT),
});

// 여러 방식으로 읽고 한글이 가장 많이 읽힌 결과를 고름
for (const [name, prepare] of preprocessFor(canvas)) {
  const bubbles = await readBubbles(worker, prepare(canvas));
  const hangul = countSureHangul(bubbles);
  if (!best || hangul > best.hangul) best = { preprocess: name, bubbles, hangul };
}
```

**수업 개념 적용**: 5강 `Object.freeze` (기준값·문구 목록), 2강 고차 함수 (`sort`, `map`, `filter`, 판별 함수 넘기기), 3강 함수 지향 전략 (`PREPROCESS`)

## 4. 최종 결과 (배포 사이트, 캡처 10장)

| 항목 | 결과 |
|---|---|
| 인식 그대로 분석 결과가 기대와 같음 | **9 / 10** |
| 사용자가 고친 뒤 분석 결과가 기대와 같음 | **10 / 10** |
| 화자 구분 | 69 / 75 (92%) |
| 인식 시간 | 1장에 약 2~9초 |

| 캡처 | 앱 | 결과 |
|---|---|---|
| N02, R01 | 당근 (다크·라이트) | ✅ |
| R02 | 카카오톡 모바일 | ✅ |
| N10, R09 | 중고나라 | ✅ |
| N04 | 번개장터 | ✅ (안내 문구 섞임) |
| N06, R04, R10 | 카카오톡 PC | ✅ (날짜·시간 섞임) |
| R03 | 카카오톡 PC | ❌ "카톡"을 못 읽어 외부 메신저 신호를 놓침 |

## 5. 한계와 해결 방향

- OCR은 가끔 글자를 틀림 (`오후→모후`, `카메라→가메라`) → **인식 후 사용자가 직접 고치는 단계**를 화면에 둠 (고친 뒤 10/10)
- 작고 흐린 PC 캡처에 약함 → 앱별 안내 문구·날짜 줄 거르기 보강이 다음 과제
- 자주 틀리는 탐지 단어는 오타 사전(`backend/app/input/ocr_fix.py`)으로 보정 (예: `카록→카톡`)

## 6. 쓸 만한 그림

| 그림 | 경로 |
|---|---|
| 중간 발표 OCR 결과 슬라이드 | `docs/images/ocr_result_slide.png` |
| 직접 만든 가짜 캡처 | `docs/images/ocr_sample_chat.png` |
| 실제 앱 캡처 10장 | `docs/images/samples/` |
| 시연 화면 | 배포 사이트 [캡처로 입력] 탭 (https://sagijeone.onrender.com/) |
