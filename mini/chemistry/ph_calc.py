"""pH calculator for strong/weak acids and bases, plus a simple buffer (Henderson-Hasselbalch)."""
import math

KW = 1e-14


def strong_acid(conc: float) -> float:
    """pH of a monoprotic strong acid at concentration `conc` (M), including water autoionisation."""
    h = (conc + math.sqrt(conc * conc + 4 * KW)) / 2
    return -math.log10(h)


def strong_base(conc: float) -> float:
    """pH of a strong monohydroxide base."""
    oh = (conc + math.sqrt(conc * conc + 4 * KW)) / 2
    return 14 + math.log10(oh)


def weak_acid(conc: float, ka: float) -> float:
    """pH of a weak acid solving x^2 + Ka x - Ka C = 0 exactly."""
    x = (-ka + math.sqrt(ka * ka + 4 * ka * conc)) / 2
    return -math.log10(x)


def weak_base(conc: float, kb: float) -> float:
    """pH of a weak base."""
    x = (-kb + math.sqrt(kb * kb + 4 * kb * conc)) / 2
    return 14 + math.log10(x)


def buffer(pka: float, acid: float, base: float) -> float:
    """Henderson-Hasselbalch pH for conjugate base/acid amounts."""
    return pka + math.log10(base / acid)


def main() -> None:
    print(f"0.1 M HCl        pH {strong_acid(0.1):.3f}")
    print(f"1e-8 M HCl       pH {strong_acid(1e-8):.3f}")
    print(f"0.01 M NaOH      pH {strong_base(0.01):.3f}")
    print(f"0.1 M acetic     pH {weak_acid(0.1, 1.8e-5):.3f}")
    print(f"0.1 M ammonia    pH {weak_base(0.1, 1.8e-5):.3f}")
    print(f"acetate buffer   pH {buffer(4.76, 0.1, 0.2):.3f}")


if __name__ == "__main__":
    main()
