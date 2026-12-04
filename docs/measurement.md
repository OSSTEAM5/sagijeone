# 오탐·미탐 측정 결과 (이슈 #72, #92)

- 측정일: 2026-12-03
- 표본 파일: `docs/samples.md`, `docs/samples_blind/박승배.md`, `docs/samples_blind/박태민.md`, `docs/samples_blind/신재원.md`, `docs/samples_blind/이주형.md`, `docs/samples_blind/장세은.md`, `docs/samples_blind/정윤재.md`
- 다시 만들기: 저장소 맨 위 폴더에서 `py scripts/measure.py`
- 본 표본: 탐지기를 고칠 때 본 표본 / 새 표본: 고칠 때 안 본 표본 (신재원, 이주형)

## 요약

| 그룹 | 대화 | 오탐률 | 미탐률 | 틀린 대화 |
|---|---|---|---|---|
| **전체** | 83개 (정상 40 / 위험 43) | **0.0%** (0/40) | **7.0%** (3/43) | 13개 |
| 본 표본 | 63개 (정상 30 / 위험 33) | **0.0%** (0/30) | **0.0%** (0/33) | 7개 |
| 새 표본 | 20개 (정상 10 / 위험 10) | **0.0%** (0/10) | **30.0%** (3/10) | 6개 |

- 오탐률: 정상 대화 중 신호가 나온 비율
- 미탐률: 위험 대화 중 신호를 하나도 못 잡은 비율

## 수정 전후 비교

수정 전 결과: `docs/measurement_before.md`

| 그룹 | 오탐률 (전 → 후) | 미탐률 (전 → 후) | 틀린 대화 (전 → 후) |
|---|---|---|---|
| 본 표본 | 0.0% → **0.0%** | 0.0% → **0.0%** | 9개 → **7개** |
| 새 표본 | 30.0% → **0.0%** | 30.0% → **30.0%** | 9개 → **6개** |

### 결과가 바뀐 대화

| 번호 | 그룹 | 구분 | 수정 전 | 수정 후 | 판정 |
|---|---|---|---|---|---|
| T-박태민-01 | 본 표본 | 위험 | 공식 사이트 사칭 의심 | 외부 메신저 이동 유도, 공식 사이트 사칭 의심 | 좋아짐 ✅ |
| T-신재원-10 | 새 표본 | 정상 | 빠른 입금 요구 | 없음 | 좋아짐 ✅ |
| T-이주형-08 | 새 표본 | 정상 | 계좌이체만 요구 | 없음 | 좋아짐 ✅ |
| T-이주형-10 | 새 표본 | 정상 | 빠른 입금 요구 | 없음 | 좋아짐 ✅ |
| T-정윤재-01 | 본 표본 | 위험 | 추가 입금 요구 | 외부 메신저 이동 유도, 추가 입금 요구 | 좋아짐 ✅ |

## 신호 종류별 (전체)

| 신호 | 코드 | 잡은 수 | 놓친 수 | 기대 안 했는데 나온 수 |
|---|---|---|---|---|
| 안전결제 거부 | `SAFE_PAYMENT_REFUSAL` | 3 | 2 | 2 |
| 빠른 입금 요구 | `PAYMENT_PRESSURE` | 10 | 1 | 0 |
| 계좌이체만 요구 | `BANK_TRANSFER_ONLY` | 6 | 0 | 1 |
| 외부 메신저 이동 유도 | `EXTERNAL_MESSENGER` | 11 | 0 | 0 |
| 공식 사이트와 비슷한 주소 | `URL_LOOKALIKE` | 1 | 0 | 0 |
| 공식 사이트 사칭 의심 | `URL_IMPERSONATION` | 10 | 0 | 0 |
| 단축 URL | `URL_SHORTENER` | 2 | 0 | 0 |
| IP 주소로 된 링크 | `URL_IP_ADDRESS` | 1 | 0 | 0 |
| 추가 입금 요구 | `EXTRA_PAYMENT` | 7 | 2 | 0 |
| 예금주 불일치 | `ACCOUNT_NAME_MISMATCH` | 3 | 1 | 1 |
| 수령 전 구매확정 요구 | `PURCHASE_CONFIRM_FIRST` | 2 | 0 | 0 |
| 링크에서 로그인·인증 요구 | `LINK_CREDENTIAL` | 1 | 0 | 2 |
| 의심 링크 (URL 탐지기 중 하나) | `URL_ANY` | 0 | 2 | 0 |

## 아직 탐지기가 없는 신호

표본에는 적혀 있지만 지금 코드에 탐지기가 없어서 위 표에서 뺀 신호입니다.

| 신호 이름 (표본에 적힌 그대로) | 나온 횟수 |
|---|---|
| 시세 대비 과도한 할인 미끼 | 1 |
| 가짜 입금 확인 화면 제시 | 1 |
| 물건 먼저 발송 요구 | 1 |
| 상품권 핀번호 선요구 | 1 |
| 계정 정지 사칭 | 1 |
| 해외 거주 핑계 | 1 |
| 대리 배송업체 결제 요구 | 1 |
| 택배 예약만 하고 발송 미루기 | 1 |
| 택배 예약 화면을 발송 증빙으로 제시 | 1 |

## 틀린 대화 목록

| 번호 | 그룹 | 구분 | 기대 | 실제 | 왜 틀렸나 |
|---|---|---|---|---|---|
| T-박태민-05 | 본 표본 | 위험 | 예금주 불일치, 빠른 입금 요구 | 빠른 입금 요구 | 신호가 다름 |
| T-박태민-07 | 본 표본 | 위험 | 추가 입금 요구, 공식 사이트 사칭 의심 | 공식 사이트 사칭 의심 | 신호가 다름 |
| T-신재원-01 | 새 표본 | 위험 | 외부 메신저 이동 유도, 의심 링크 (URL 탐지기 중 하나) | 외부 메신저 이동 유도 | 신호가 다름 |
| T-신재원-03 | 새 표본 | 위험 | 탐지기 없음: 가짜 입금 확인 화면 제시, 물건 먼저 발송 요구 | 없음 | 미탐 |
| T-신재원-05 | 새 표본 | 위험 | 빠른 입금 요구 + 탐지기 없음: 상품권 핀번호 선요구 | 없음 | 미탐 |
| T-신재원-07 | 새 표본 | 위험 | 공식 사이트 사칭 의심 + 탐지기 없음: 계정 정지 사칭 | 링크에서 로그인·인증 요구, 공식 사이트 사칭 의심 | 신호가 다름 |
| T-신재원-09 | 새 표본 | 위험 | 추가 입금 요구 + 탐지기 없음: 해외 거주 핑계, 대리 배송업체 결제 요구 | 없음 | 미탐 |
| T-이주형-03 | 새 표본 | 위험 | 예금주 불일치, 계좌이체만 요구, 빠른 입금 요구, 안전결제 거부 | 예금주 불일치, 계좌이체만 요구, 빠른 입금 요구 | 신호가 다름 |
| T-장세은-01 | 본 표본 | 위험 | 외부 메신저 이동 유도 | 외부 메신저 이동 유도, 안전결제 거부 | 신호가 다름 |
| T-장세은-03 | 본 표본 | 위험 | 안전결제 거부 | 예금주 불일치, 계좌이체만 요구 | 신호가 다름 |
| T-장세은-04 | 본 표본 | 위험 | 공식 사이트 사칭 의심 | 링크에서 로그인·인증 요구, 공식 사이트 사칭 의심 | 신호가 다름 |
| T-정윤재-03 | 본 표본 | 위험 | 공식 사이트 사칭 의심 | 안전결제 거부, 공식 사이트 사칭 의심 | 신호가 다름 |
| T-정윤재-09 | 본 표본 | 위험 | 외부 메신저 이동 유도, 빠른 입금 요구, 의심 링크 (URL 탐지기 중 하나) | 외부 메신저 이동 유도, 빠른 입금 요구 | 신호가 다름 |

<!-- summary-json: {"groups": {"본 표본": {"normal": 30, "risky": 33, "fp": 0, "fn": 0, "wrong": 7}, "새 표본": {"normal": 10, "risky": 10, "fp": 0, "fn": 3, "wrong": 6}}, "samples": {"N01": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "N02": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "N03": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "N04": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "N05": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "N06": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "N07": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "N08": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "N09": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "N10": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "R01": {"group": "본 표본", "kind": "위험", "actual": ["SAFE_PAYMENT_REFUSAL"], "correct": true}, "R02": {"group": "본 표본", "kind": "위험", "actual": ["PAYMENT_PRESSURE"], "correct": true}, "R03": {"group": "본 표본", "kind": "위험", "actual": ["EXTERNAL_MESSENGER"], "correct": true}, "R04": {"group": "본 표본", "kind": "위험", "actual": ["BANK_TRANSFER_ONLY"], "correct": true}, "R05": {"group": "본 표본", "kind": "위험", "actual": ["URL_LOOKALIKE"], "correct": true}, "R06": {"group": "본 표본", "kind": "위험", "actual": ["URL_IMPERSONATION"], "correct": true}, "R07": {"group": "본 표본", "kind": "위험", "actual": ["URL_SHORTENER"], "correct": true}, "R08": {"group": "본 표본", "kind": "위험", "actual": ["URL_IP_ADDRESS"], "correct": true}, "R09": {"group": "본 표본", "kind": "위험", "actual": ["BANK_TRANSFER_ONLY", "SAFE_PAYMENT_REFUSAL"], "correct": true}, "R10": {"group": "본 표본", "kind": "위험", "actual": ["EXTERNAL_MESSENGER", "PAYMENT_PRESSURE", "URL_SHORTENER"], "correct": true}, "T-박승배-01": {"group": "본 표본", "kind": "위험", "actual": ["EXTERNAL_MESSENGER", "URL_IMPERSONATION"], "correct": true}, "T-박승배-02": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-박승배-03": {"group": "본 표본", "kind": "위험", "actual": ["EXTRA_PAYMENT"], "correct": true}, "T-박승배-04": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-박승배-05": {"group": "본 표본", "kind": "위험", "actual": ["ACCOUNT_NAME_MISMATCH", "PAYMENT_PRESSURE"], "correct": true}, "T-박승배-06": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-박승배-07": {"group": "본 표본", "kind": "위험", "actual": ["EXTERNAL_MESSENGER", "URL_IMPERSONATION"], "correct": true}, "T-박승배-08": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-박승배-09": {"group": "본 표본", "kind": "위험", "actual": ["BANK_TRANSFER_ONLY", "SAFE_PAYMENT_REFUSAL"], "correct": true}, "T-박승배-10": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-박태민-01": {"group": "본 표본", "kind": "위험", "actual": ["EXTERNAL_MESSENGER", "URL_IMPERSONATION"], "correct": true}, "T-박태민-02": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-박태민-03": {"group": "본 표본", "kind": "위험", "actual": ["EXTRA_PAYMENT"], "correct": true}, "T-박태민-04": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-박태민-05": {"group": "본 표본", "kind": "위험", "actual": ["PAYMENT_PRESSURE"], "correct": false}, "T-박태민-06": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-박태민-07": {"group": "본 표본", "kind": "위험", "actual": ["URL_IMPERSONATION"], "correct": false}, "T-박태민-08": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-박태민-09": {"group": "본 표본", "kind": "위험", "actual": ["PAYMENT_PRESSURE"], "correct": true}, "T-박태민-10": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-신재원-01": {"group": "새 표본", "kind": "위험", "actual": ["EXTERNAL_MESSENGER"], "correct": false}, "T-신재원-02": {"group": "새 표본", "kind": "정상", "actual": [], "correct": true}, "T-신재원-03": {"group": "새 표본", "kind": "위험", "actual": [], "correct": false}, "T-신재원-04": {"group": "새 표본", "kind": "정상", "actual": [], "correct": true}, "T-신재원-05": {"group": "새 표본", "kind": "위험", "actual": [], "correct": false}, "T-신재원-06": {"group": "새 표본", "kind": "정상", "actual": [], "correct": true}, "T-신재원-07": {"group": "새 표본", "kind": "위험", "actual": ["LINK_CREDENTIAL", "URL_IMPERSONATION"], "correct": false}, "T-신재원-08": {"group": "새 표본", "kind": "정상", "actual": [], "correct": true}, "T-신재원-09": {"group": "새 표본", "kind": "위험", "actual": [], "correct": false}, "T-신재원-10": {"group": "새 표본", "kind": "정상", "actual": [], "correct": true}, "T-이주형-01": {"group": "새 표본", "kind": "위험", "actual": ["EXTERNAL_MESSENGER", "URL_IMPERSONATION"], "correct": true}, "T-이주형-02": {"group": "새 표본", "kind": "정상", "actual": [], "correct": true}, "T-이주형-03": {"group": "새 표본", "kind": "위험", "actual": ["ACCOUNT_NAME_MISMATCH", "BANK_TRANSFER_ONLY", "PAYMENT_PRESSURE"], "correct": false}, "T-이주형-04": {"group": "새 표본", "kind": "정상", "actual": [], "correct": true}, "T-이주형-05": {"group": "새 표본", "kind": "위험", "actual": ["EXTRA_PAYMENT"], "correct": true}, "T-이주형-06": {"group": "새 표본", "kind": "정상", "actual": [], "correct": true}, "T-이주형-07": {"group": "새 표본", "kind": "위험", "actual": ["LINK_CREDENTIAL", "URL_IMPERSONATION"], "correct": true}, "T-이주형-08": {"group": "새 표본", "kind": "정상", "actual": [], "correct": true}, "T-이주형-09": {"group": "새 표본", "kind": "위험", "actual": ["PURCHASE_CONFIRM_FIRST"], "correct": true}, "T-이주형-10": {"group": "새 표본", "kind": "정상", "actual": [], "correct": true}, "T-장세은-01": {"group": "본 표본", "kind": "위험", "actual": ["EXTERNAL_MESSENGER", "SAFE_PAYMENT_REFUSAL"], "correct": false}, "T-장세은-02": {"group": "본 표본", "kind": "위험", "actual": ["EXTRA_PAYMENT"], "correct": true}, "T-장세은-03": {"group": "본 표본", "kind": "위험", "actual": ["ACCOUNT_NAME_MISMATCH", "BANK_TRANSFER_ONLY"], "correct": false}, "T-장세은-04": {"group": "본 표본", "kind": "위험", "actual": ["LINK_CREDENTIAL", "URL_IMPERSONATION"], "correct": false}, "T-장세은-05": {"group": "본 표본", "kind": "위험", "actual": ["EXTERNAL_MESSENGER", "PAYMENT_PRESSURE"], "correct": true}, "T-장세은-06": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-장세은-07": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-장세은-08": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-장세은-09": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-장세은-10": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-정윤재-01": {"group": "본 표본", "kind": "위험", "actual": ["EXTERNAL_MESSENGER", "EXTRA_PAYMENT"], "correct": true}, "T-정윤재-02": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-정윤재-03": {"group": "본 표본", "kind": "위험", "actual": ["SAFE_PAYMENT_REFUSAL", "URL_IMPERSONATION"], "correct": false}, "T-정윤재-04": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-정윤재-05": {"group": "본 표본", "kind": "위험", "actual": ["BANK_TRANSFER_ONLY", "PAYMENT_PRESSURE"], "correct": true}, "T-정윤재-06": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-정윤재-07": {"group": "본 표본", "kind": "위험", "actual": ["ACCOUNT_NAME_MISMATCH", "BANK_TRANSFER_ONLY"], "correct": true}, "T-정윤재-08": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-정윤재-09": {"group": "본 표본", "kind": "위험", "actual": ["EXTERNAL_MESSENGER", "PAYMENT_PRESSURE"], "correct": false}, "T-정윤재-10": {"group": "본 표본", "kind": "정상", "actual": [], "correct": true}, "T-정윤재-11": {"group": "본 표본", "kind": "위험", "actual": ["EXTRA_PAYMENT", "PAYMENT_PRESSURE"], "correct": true}, "T-정윤재-12": {"group": "본 표본", "kind": "위험", "actual": ["PURCHASE_CONFIRM_FIRST"], "correct": true}, "T-정윤재-13": {"group": "본 표본", "kind": "위험", "actual": ["EXTRA_PAYMENT"], "correct": true}}} -->
