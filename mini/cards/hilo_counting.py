"""Hi-Lo card counting in a simplified blackjack: bet big when the true count is high."""
import random

HILO = {2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 0, 8: 0, 9: 0, 10: -1, 1: -1}


def hand_value(h):
    t = sum(h)
    return t + 10 if 1 in h and t + 10 <= 21 else t


def play_shoe(rng, decks=6, spread=True):
    shoe = [min(r, 10) for r in range(1, 14) for _ in range(4 * decks)]
    rng.shuffle(shoe)
    running, profit = 0, 0.0
    while len(shoe) > 52 * 1.5:
        tc = running / (len(shoe) / 52)
        bet = max(1, min(8, int(tc) - 1)) if spread and tc >= 2 else 1
        p, d = [shoe.pop(), shoe.pop()], [shoe.pop(), shoe.pop()]
        seen = p + d[:1]
        while hand_value(p) < 17:
            c = shoe.pop(); p.append(c); seen.append(c)
        pv = hand_value(p)
        seen.append(d[1])
        if pv <= 21:
            while hand_value(d) < 17:
                c = shoe.pop(); d.append(c); seen.append(c)
        dv = hand_value(d)
        profit += bet if pv <= 21 and (dv > 21 or pv > dv) else 0 if pv == dv and pv <= 21 else -bet
        running += sum(HILO[c] for c in seen)
    return profit


if __name__ == "__main__":
    rng = random.Random(1)
    for spread in (False, True):
        tot = sum(play_shoe(rng, spread=spread) for _ in range(300))
        print("count-based bet spread" if spread else "flat bet", "net units over 300 shoes:", round(tot, 1))
