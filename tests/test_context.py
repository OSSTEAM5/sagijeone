from app.pipeline import analyze


def test_question_with_mark_is_not_flagged():
    r = analyze("판매자: 안전결제 안 되나요?")
    assert r["signals"] == []


def test_question_without_mark_is_not_flagged():
    r = analyze("판매자: 안전결제 안 되나요")
    assert r["signals"] == []


def test_refusal_is_still_flagged():
    r = analyze("판매자: 안전결제는 안 해요")
    assert len(r["signals"]) == 1


def test_malgo_request_is_still_flagged():
    r = analyze("판매자: 안전결제 말고 계좌로 하면 안될까요?")
    assert len(r["signals"]) == 1


# ---- #32: 거부 + 질문이 한 메시지에 섞인 경우 ----
def test_refusal_then_question_is_flagged():
    r = analyze("판매자: 안전결제는 안 해요. 괜찮나요?")
    assert [s["code"] for s in r["signals"]] == ["SAFE_PAYMENT_REFUSAL"]


def test_refusal_then_question_with_exclamation_is_flagged():
    r = analyze("판매자: 안전결제는 안 해요! 그래도 사실 건가요?")
    assert [s["code"] for s in r["signals"]] == ["SAFE_PAYMENT_REFUSAL"]


def test_greeting_then_question_is_not_flagged():
    """앞 문장은 평범하고, 신호가 걸린 문장이 질문이면 여전히 거름"""
    r = analyze("판매자: 안녕하세요. 안전결제 안 되나요?")
    assert r["signals"] == []


def test_url_dot_is_not_split():
    """주소 속 '.'에서 문장을 나누면 안 됨"""
    r = analyze("판매자: 결제는 https://daangn-pay.com/order 로 해주세요. 괜찮죠?")
    assert [s["code"] for s in r["signals"]] == ["URL_LOOKALIKE"]

# ---- #92: 부탁하는 말은 질문 모양이어도 신호를 지우지 않음 ----
def test_messenger_request_with_question_is_flagged():
    """'~주실래요?'는 질문이 아니라 부탁 → 외부 메신저 유도가 나와야 함"""
    r = analyze("판매자: 카톡 아이디 abc123으로 연락 주실래요?")
    assert "EXTERNAL_MESSENGER" in [s["code"] for s in r["signals"]]


def test_messenger_suggestion_with_question_is_flagged():
    """T-정윤재-01: '카톡으로 얘기하실래요?'"""
    r = analyze("판매자: 근데 여기 알림이 잘 안 와서 카톡으로 얘기하실래요?")
    assert "EXTERNAL_MESSENGER" in [s["code"] for s in r["signals"]]


def test_messenger_request_with_can_you_is_flagged():
    """T-박태민-01: '~주실 수 있나요?'"""
    r = analyze("판매자: 앱 알림이 자꾸 안떠서요 카톡 fake_trade99 로 톡 주실수있나요?")
    assert "EXTERNAL_MESSENGER" in [s["code"] for s in r["signals"]]


def test_purchase_confirm_request_with_question_is_flagged():
    r = analyze("판매자: 앱에서 구매확정만 먼저 눌러주실래요?")
    assert "PURCHASE_CONFIRM_FIRST" in [s["code"] for s in r["signals"]]


def test_refusal_question_is_still_filtered():
    """안전결제 거부는 계속 질문 필터 적용 (#32 동작 유지)"""
    r = analyze("구매자: 안전결제 안 되나요?")
    assert r["signals"] == []
