"""Leslie matrix: age-structured population projection and its dominant growth rate."""

FERTILITY = [0.0, 1.2, 1.8, 0.9]
SURVIVAL = [0.6, 0.8, 0.5]  # survival from age class i to i+1


def project(pop: list[float]) -> list[float]:
    births = sum(f * n for f, n in zip(FERTILITY, pop))
    return [births] + [s * n for s, n in zip(SURVIVAL, pop)]


if __name__ == "__main__":
    pop = [100.0, 50.0, 20.0, 5.0]
    total = sum(pop)
    lam = 1.0
    for year in range(1, 31):
        pop = project(pop)
        new_total = sum(pop)
        lam, total = new_total / total, new_total
        if year % 5 == 0:
            print(f"year {year:2}: total {total:10.1f}  lambda {lam:.4f}  "
                  + " ".join(f"{n / total:.2f}" for n in pop))
    print("long-run growth:", "growing" if lam > 1.001 else "declining" if lam < 0.999 else "stable")
