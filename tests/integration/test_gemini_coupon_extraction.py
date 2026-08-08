from dealflow.ai.gemini import extract_coupons


def test_extract_multiple_coupons():
    result = extract_coupons(
        "Cupom: SAVE20 ou PRIME10 no checkout"
    )

    assert result == ["SAVE20", "PRIME10"]


def test_extract_single_coupon_from_portuguese_message():
    result = extract_coupons(
        "CUPOM: BLACKFRIDAY25 válido até domingo"
    )

    assert result == ["BLACKFRIDAY25"]


def test_return_none_when_no_coupon_exists():
    result = extract_coupons(
        "Oferta especial por tempo limitado, aproveite!"
    )

    assert result is None


def test_preserve_coupon_format():
    result = extract_coupons(
        "Cupom: SAVE-20_BR ou Black_Friday-50"
    )

    assert result == ["SAVE-20_BR", "Black_Friday-50"]