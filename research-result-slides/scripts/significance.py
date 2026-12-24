"""Convert an original p-value to the default TeX significance marker."""
import argparse
from decimal import Decimal, InvalidOperation


def tex_stars(p):
    """Return a marker for a valid p-value, never a missing-value substitute."""
    try:
        value = Decimal(str(p))
    except InvalidOperation as exc:
        raise ValueError("An unrounded numeric p-value is required.") from exc
    if not value.is_finite() or not 0 <= value <= 1:
        raise ValueError("The p-value must be finite and between 0 and 1.")
    for limit, stars in (("0.01", "***"), ("0.05", "**"), ("0.10", "*")):
        if value < Decimal(limit):
            return r"\sig{" + stars + "}"
    return ""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("p", nargs="+", help="Original numeric p-values (0 to 1)")
    args = parser.parse_args()
    try:
        values = [(p, tex_stars(p)) for p in args.p]
    except ValueError as exc:
        parser.error(str(exc))
    for p, marker in values:
        print(p, marker or "(no stars)", sep="\t")
