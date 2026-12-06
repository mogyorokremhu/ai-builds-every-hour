"""Rough month-by-month visibility: which RA is on the meridian at local midnight."""
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
# approximate RA (hours) of the Sun on the 21st of each month
SUN_RA = [20.0, 22.1, 23.9, 1.9, 3.9, 6.0, 8.1, 10.1, 12.0, 14.0, 16.0, 18.0]
ZODIAC_RA = {"Aries": 2, "Taurus": 4.5, "Gemini": 7, "Cancer": 8.5, "Leo": 10.5, "Virgo": 13,
             "Libra": 15, "Scorpius": 17, "Sagittarius": 19, "Capricornus": 21, "Aquarius": 22.5, "Pisces": 0.5}


def midnight_ra(month: int) -> float:
    """RA on the meridian at midnight is opposite the Sun (+12h)."""
    return (SUN_RA[month] + 12) % 24


def best_zodiac(month: int) -> str:
    ra = midnight_ra(month)
    return min(ZODIAC_RA, key=lambda k: min(abs(ZODIAC_RA[k] - ra), 24 - abs(ZODIAC_RA[k] - ra)))


if __name__ == "__main__":
    assert best_zodiac(5) == "Sagittarius" or best_zodiac(5) == "Scorpius"
    for i, m in enumerate(MONTHS):
        print(f"{m}: midnight RA {midnight_ra(i):4.1f}h  -> {best_zodiac(i)}")
