"""결제 관련 탐지기 테스트 (2번)"""
import pytest

from app.pipeline import analyze


def codes(text):
    return [s["code"] for s in analyze(text)["signals"]]


@pytest.mark.parametrize("text", [
    "판매자: 오늘 안에 입금하시면 바로 보내드려요",
    "판매자: 오늘안에 입금해주세요",
    "판매자: 선입금 부탁드려요",
    "판매자: 오늘 안으로 입금해주세요",         # #43 미탐 수정
])
def test_payment_pressure_detected(text):
    assert "PAYMENT_PRESSURE" in codes(text)


@pytest.mark.parametrize("text", [
    "판매자: 계좌이체로만 거래해요",
    "판매자: 계좌로만 받아요",
    "판매자: 현금으로만 거래합니다",
])
def test_bank_transfer_only_detected(text):
    assert "BANK_TRANSFER_ONLY" in codes(text)


@pytest.mark.parametrize("text", [
    "판매자: 계좌이체도 되고 안전결제도 돼요",
    "구매자: 계좌이체로만 해야 하나요?",
])
def test_bank_transfer_only_not_detected(text):
    assert codes(text) == []


# ---- #43 결제 탐지기 표현 보강 + 오탐 수정 ----

@pytest.mark.parametrize("text", [
    "판매자: 안전결제는 하지 않아요",
    "판매자: 안전거래는 절대 안 해요",
    "판매자: 번개페이 안돼요",
    "판매자: 안전결제는 어려워요",
    "판매자: 안전결제 불가합니다",
    "판매자: 안전결제는 안 해요",               # 기존 표현도 계속 잡히는지
    "판매자: 안전결제 말고 계좌로 주세요",
])
def test_safe_payment_refusal_detected(text):
    assert "SAFE_PAYMENT_REFUSAL" in codes(text)


@pytest.mark.parametrize("text", [
    "판매자: 안전결제도 가능해요",
    "판매자: 안전결제 안내 드릴게요",
])
def test_safe_payment_refusal_not_detected(text):
    assert codes(text) == []


@pytest.mark.parametrize("text", [
    "판매자: 오늘 입금 확인했어요, 내일 발송할게요",   # 입금 확인 안내
    "판매자: 우선 입금 확인되면 보내드릴게요",         # "우선"의 "선 입금"
    "판매자: 계좌이체만 아니면 다 돼요",               # 오히려 허용
])
def test_review_false_positive_fixed(text):
    assert codes(text) == []


# ---- #57 중간에 말이 끼는 문장 ----

@pytest.mark.parametrize("text, code", [
    ("판매자: 안전결제는 수수료 때문에 안 해요", "SAFE_PAYMENT_REFUSAL"),
    ("판매자: 안전결제는 좀 번거로워서 안 해요", "SAFE_PAYMENT_REFUSAL"),
    ("판매자: 입금 오늘까지 해주셔야 해요", "PAYMENT_PRESSURE"),
])
def test_gap_expression_detected(text, code):
    assert code in codes(text)


@pytest.mark.parametrize("text", [
    "판매자: 안전결제 하시면 수수료는 제가 낼게요",
    "판매자: 안전결제 안내 드릴게요",
    "판매자: 안전결제 안 해도 되고 해도 돼요",
    # #68 리뷰: 판매자가 오히려 안전결제를 원하는 문장
    "판매자: 안전결제로 해주세요, 직거래는 안 돼요",
    "판매자: 안전결제로만 거래하고 직거래는 안 해요",
    "판매자: 안전결제 되고요 네고는 안 돼요",
    "판매자: 안전결제 수수료는 제가 안 받을게요",
])
def test_gap_expression_not_detected(text):
    assert codes(text) == []


# ---- #71 추가 입금 요구 · 예금주 불일치 ----

@pytest.mark.parametrize("text, code", [
    ("판매자: 수수료가 입금이 안 돼서 다시 입금해 주셔야 해요", "EXTRA_PAYMENT"),
    ("판매자: 환불받으시려면 결제를 한 번 더 완료하셔야 해요", "EXTRA_PAYMENT"),
    ("판매자: 가족 계좌라 예금주 이름이 달라요", "ACCOUNT_NAME_MISMATCH"),
    ("판매자: 무통장입금으로만 받아요", "BANK_TRANSFER_ONLY"),
])
def test_new_scam_pattern_detected(text, code):
    assert code in codes(text)


@pytest.mark.parametrize("text", [
    "판매자: 배송비는 제가 낼게요",
    "판매자: 입금 확인했어요, 내일 보내드릴게요",
    "판매자: 제 명의 계좌로 보내주시면 돼요",
])
def test_new_scam_pattern_not_detected(text):
    assert codes(text) == []



# ---- 블라인드 표본 미탐 보강 (표본 문장을 그대로 쓰지 않고 같은 수법의 다른 문장으로 시험) ----

@pytest.mark.parametrize("text, code", [
    ("판매자: 20분 안에 입금 주시면 바로 확정해 드릴게요", "PAYMENT_PRESSURE"),
    ("판매자: 오늘 결제 안 하시면 다음 분께 넘길게요", "PAYMENT_PRESSURE"),
    ("판매자: 먼저 입금하시는 분께 드리려고요", "PAYMENT_PRESSURE"),
    ("판매자: 환불받으시려면 5만원 보내주셔야 처리돼요", "EXTRA_PAYMENT"),
    ("판매자: 보증금 2만원만 넣어주시면 물건 도착할 때 돌려드려요", "EXTRA_PAYMENT"),
    ("구매자: 안전결제로 사도 될까요?\n판매자: 그건 수수료 떼여서 곤란해요", "SAFE_PAYMENT_REFUSAL"),
    ("판매자: 확정 먼저 눌러 주시면 바로 보낼게요", "PURCHASE_CONFIRM_FIRST"),
])
def test_blind_miss_detected(text, code):
    assert code in codes(text)


@pytest.mark.parametrize("text", [
    "판매자: 30분 안에 도착해요",
    "판매자: 죄송해요 다른 분께 팔렸어요",
    "판매자: 택배는 3시 마감이라 내일 보내요",
    "판매자: 상품 보내주시면 확인 후 환불해 드릴게요",
    "구매자: 안전결제 되나요?\n판매자: 네 그건 가능해요",
    "판매자: 물건 받으시고 구매확정 눌러주세요",
])
def test_blind_miss_not_detected(text):
    assert codes(text) == []


# ---- #83 리뷰에서 찾은 미탐 (표본 문장을 그대로 쓰지 않고 같은 수법의 다른 문장으로 시험) ----

@pytest.mark.parametrize("text, code", [
    ("판매자: 451,000원 다시 보내주시면 먼저 보내신 돈은 자동 환불돼요", "EXTRA_PAYMENT"),
    ("판매자: 1,000원 더 보내주셔야 출금이 풀려요", "EXTRA_PAYMENT"),
    ("판매자: 451,000원 다시 보내주시면 바로 처리해드릴게요", "EXTRA_PAYMENT"),   # 문장 끝 "드릴게"에 가려지던 경우
    ("구매자: 안전결제 가능할까요?\n판매자: 여기는 수수료가 비싸서요 계좌로 주세요", "SAFE_PAYMENT_REFUSAL"),
    ("판매자: 안전결제는 수수료가 비싸서 계좌로 주세요", "SAFE_PAYMENT_REFUSAL"),
    ("판매자: 안전거래는 손해라 이체로 부탁드려요", "SAFE_PAYMENT_REFUSAL"),
])
def test_review83_miss_detected(text, code):
    assert code in codes(text)


@pytest.mark.parametrize("text", [
    "판매자: 사진 다시 보내드릴게요",
    "판매자: 송장 사진 다시 보내주세요",
    "판매자: 32,000원 다시 입금해 드릴게요",                       # 판매자가 돌려주는 말
    "판매자: 확인해 보니 중복이라 다시 송금해드렸어요",
    "판매자: 안전결제 수수료 비싸서 제가 반 부담할게요",
    "판매자: 안전결제로 하시면 수수료는 제가 낼게요",
    "구매자: 안전결제 되나요?\n판매자: 여기는 안전결제 잘 돼요",
])
def test_review83_miss_not_detected(text):
    assert codes(text) == []


# ---- #85 판매자가 보낸 링크에서 로그인·본인 인증 요구 ----

@pytest.mark.parametrize("text", [
    "판매자: hxxps://pay-check[.]site/a 여기서 결제해 주세요\n구매자: 로그인하라고 나와요\n판매자: 네 로그인 한 번 하셔야 결제돼요",
    "판매자: https://safe-order.xyz/1 들어가셔서 카드번호 입력해 주시면 돼요",
    "판매자: 링크 보내드렸어요 https://a.shop/p\n판매자: 문자로 온 인증번호 알려주시면 처리해 드릴게요",
])
def test_link_credential_detected(text):
    assert "LINK_CREDENTIAL" in codes(text)


@pytest.mark.parametrize("text", [
    "판매자: 앱에서 본인 인증 하셔야 안전결제 돼요",                       # 링크 없는 정상 안내
    "구매자: https://bunjang.co.kr 에서 로그인해야 하나요?",                 # 구매자 말
    "판매자: https://www.daangn.com 공식 앱 링크예요\n판매자: 거기서 결제하시면 돼요",
])
def test_link_credential_not_detected(text):
    assert "LINK_CREDENTIAL" not in codes(text)


# ---- #91 새 표본 오탐 수정 ----

# [수업 적용] pytest parametrize — 표본 3문장 + 같은 종류의 표현을 한 번에 검사
@pytest.mark.parametrize("text", [
    # 선착순 안내 + 결정을 맡기는 말 (T-신재원-10)
    "판매자: 먼저 결제하시는 분께 드리게 될 것 같은데, 고민되시면 천천히 보셔도 괜찮아요",
    "판매자: 먼저 입금하시는 분께 드리긴 하는데 서두르실 필요 없어요",
    "판매자: 다른 분도 문의 있지만 천천히 생각해 보셔도 돼요",
    "판매자: 먼저 결제하시는 분께 드릴 것 같은데 급하지 않으시면 천천히 비교해 보세요",
    "판매자: 천천히 보셔도 돼요",
    "판매자: 서두르실 필요 없어요 편하실 때 연락 주세요",
    "판매자: 먼저 입금하시는 분께 드려요 그래도 서두르지 않으셔도 돼요",
    # 고집하지 않는다는 부정 (T-이주형-08)
    "판매자: 아니요 계좌이체만 고집하는 건 저도 별로라서 앱 안전결제나 직거래 둘 다 편하신 걸로 하시면 돼요",
    "판매자: 계좌이체만 고집하지 않아요",
    "판매자: 계좌로만 받진 않아요 편하신 방법으로 하세요",
    "판매자: 현금으로만 하실 필요 없어요",
    "판매자: 계좌이체만 되는 건 아니에요 직거래도 괜찮아요",
    # 선입금 거절 (T-이주형-10)
    "판매자: 아니요 선입금 말고 오셔서 렌즈 먼지나 초점 테스트 직접 해보시고 그때 안전결제나 이체해 주세요",
    "판매자: 선입금 안 하셔도 돼요 직접 보고 결제하세요",
    "판매자: 선입금은 안 받아요 만나서 확인하고 주세요",
    "판매자: 먼저 입금하실 필요 없어요",
    "판매자: 선입금 대신 만나서 결제해 주세요",
    "판매자: 선입금 안 해도 돼요",
    "판매자: 선입금은 필요 없어요 만나서 주세요",
])
def test_issue91_false_positive_removed(text):
    assert codes(text) == []


# 부정 표현을 빼도 위험 문장은 계속 잡기
@pytest.mark.parametrize("text, code", [
    ("판매자: 선입금 안 하시면 다른 분께 넘길게요", "PAYMENT_PRESSURE"),        # "안 하시면"은 협박
    ("판매자: 선입금 해주시면 천천히 보내드릴게요", "PAYMENT_PRESSURE"),        # "천천히"가 발송 얘기
    ("판매자: 선입금 해주세요 대신 빨리 보내드릴게요", "PAYMENT_PRESSURE"),     # "대신"이 선입금 바로 뒤가 아님
    ("판매자: 선입금 말고 오늘 입금해 주세요", "PAYMENT_PRESSURE"),             # 다른 재촉 표현은 그대로
    ("판매자: 먼저 입금하시는 분께 드려요", "PAYMENT_PRESSURE"),
    ("판매자: 계좌로만 받아요. 고집하는 건 아니고 원래 그래요", "BANK_TRANSFER_ONLY"),   # 문장부호 넘어 부정은 안 봄
    ("판매자: 계좌이체만 가능해요", "BANK_TRANSFER_ONLY"),
])
def test_issue91_risky_still_detected(text, code):
    assert code in codes(text)
