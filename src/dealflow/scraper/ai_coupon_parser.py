import re

from dealflow.ai import extract_coupons


COUPON_KEYWORD_PATTERN = re.compile(
    r"\bcupom\b|\bcupons\b",
    re.IGNORECASE,
)

def extract_coupon_line(message: str) -> str | None:
    for line in message.splitlines():
        line = line.strip()

        if COUPON_KEYWORD_PATTERN.search(line):
            return line

    return None


def extract_coupons_from_message(message: str) -> list[str] | None:
    coupon_line = extract_coupon_line(message)

    if coupon_line is None:
        return None

    return extract_coupons(coupon_line)