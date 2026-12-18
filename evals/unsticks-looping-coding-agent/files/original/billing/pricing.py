from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")


def money(value):
    """Round a number to whole cents, half up."""
    return Decimal(str(value)).quantize(CENT, rounding=ROUND_HALF_UP)


def apply_percent(total, percent):
    """Take percent off total, rounded to cents."""
    return money(Decimal(total) * (Decimal(100) - Decimal(percent)) / Decimal(100))
