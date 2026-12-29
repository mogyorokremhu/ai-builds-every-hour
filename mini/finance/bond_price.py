"""Price a plain annual-coupon bond from its yield. Run: python bond_price.py."""


def bond_price(face: float, coupon_rate: float, ytm: float, years: int) -> float:
    """Present value of coupons plus face value at yield `ytm` (decimals)."""
    c = face * coupon_rate
    pv = sum(c / (1 + ytm) ** t for t in range(1, years + 1))
    return pv + face / (1 + ytm) ** years


if __name__ == "__main__":
    print("yield  price (5% coupon, 10y, face 1000)")
    for y in (0.03, 0.04, 0.05, 0.06, 0.07):
        print(f"{y:5.0%}  {bond_price(1000, 0.05, y, 10):8.2f}")
