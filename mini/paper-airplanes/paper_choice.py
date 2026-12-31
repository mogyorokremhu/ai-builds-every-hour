"""Compare paper weights (gsm) for a standard A4 dart: mass, wing loading and stall speed."""
from stall_speed import stall_speed

A4_AREA = 0.210 * 0.297  # m^2


def compare(gsm_list=(60, 80, 100, 160)):
    rows = []
    for gsm in gsm_list:
        mass = gsm * A4_AREA / 1000
        wing = A4_AREA * 0.45  # about 45% of the sheet ends up as wing
        rows.append((gsm, mass * 1000, mass * 9.81 / wing, stall_speed(mass, wing)))
    return rows


def main() -> None:
    rows = compare()
    print("gsm  mass(g)  loading(N/m2)  stall(m/s)")
    for g, m, l, v in rows:
        print(f"{g:>3}  {m:7.2f}  {l:13.2f}  {v:9.2f}")
    assert [r[3] for r in rows] == sorted(r[3] for r in rows)  # heavier paper stalls faster
    assert abs(rows[1][1] - 4.99) < 0.05


if __name__ == "__main__":
    main()
