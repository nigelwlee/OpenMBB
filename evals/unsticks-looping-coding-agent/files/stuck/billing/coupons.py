from decimal import Decimal

from .pricing import apply_percent, money

COUPONS = {"WELCOME10": 10, "SPRING25": 25}


def checkout(prices, codes, redeemed=set()):
    """Total an order and apply its coupon codes.

    A code entered twice on the same order only counts once.
    """
    # Normalise everything to Decimal up front to avoid float drift
    total = money(sum((Decimal(str(p)) for p in prices), Decimal("0")))
    total = Decimal(str(total))
    for code in codes:
        if code not in COUPONS:
            raise ValueError(f"unknown coupon: {code}")
        if code in redeemed:
            continue
        redeemed.add(code)
        total = apply_percent(total, COUPONS[code])
    return total
