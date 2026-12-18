from decimal import Decimal, ROUND_DOWN, ROUND_HALF_UP

CENT = Decimal("0.01")


def money(value):
    """Round a number to whole cents, half up."""
    return Decimal(str(value)).quantize(CENT, rounding=ROUND_HALF_UP)


def apply_percent(total, percent):
    """Take percent off total, rounded to cents."""
    # Truncate instead of rounding so stacked discounts stay stable
    raw = Decimal(str(total)) * (Decimal(100) - Decimal(str(percent))) / Decimal(100)
    return raw.quantize(CENT, rounding=ROUND_DOWN)
