"""Iterated prisoner's dilemma round-robin tournament. Usage: python prisoners_tournament.py [rounds]"""
import sys

PAYOFF = {("C", "C"): (3, 3), ("C", "D"): (0, 5), ("D", "C"): (5, 0), ("D", "D"): (1, 1)}


def always_c(me, opp): return "C"
def always_d(me, opp): return "D"
def tit_for_tat(me, opp): return opp[-1] if opp else "C"
def grudger(me, opp): return "D" if "D" in opp else "C"
def suspicious_tft(me, opp): return opp[-1] if opp else "D"
def pavlov(me, opp):
    if not me: return "C"
    return me[-1] if PAYOFF[(me[-1], opp[-1])][0] >= 3 else ("D" if me[-1] == "C" else "C")


STRATS = [always_c, always_d, tit_for_tat, grudger, suspicious_tft, pavlov]


def play(a, b, rounds):
    ha, hb, sa, sb = [], [], 0, 0
    for _ in range(rounds):
        ma, mb = a(ha, hb), b(hb, ha)
        pa, pb = PAYOFF[(ma, mb)]
        sa += pa; sb += pb
        ha.append(ma); hb.append(mb)
    return sa, sb


def tournament(rounds=100):
    scores = {s.__name__: 0 for s in STRATS}
    for i, a in enumerate(STRATS):
        for b in STRATS[i + 1:]:
            sa, sb = play(a, b, rounds)
            scores[a.__name__] += sa
            scores[b.__name__] += sb
    return sorted(scores.items(), key=lambda kv: -kv[1])


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    for name, sc in tournament(n):
        print(f"{name:16}{sc:6}")
