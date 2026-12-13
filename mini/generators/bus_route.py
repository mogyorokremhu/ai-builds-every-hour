"""Random bus route generator: number plus a chain of stops. Usage: python bus_route.py [count] [seed]"""
import random
import sys

PLACES = ["Market Square", "Old Mill", "Hospital", "Station", "University", "Harbour", "Park Gate",
          "Library", "Stadium", "Airport", "Castle Hill", "Riverside", "Town Hall", "Cemetery Rd"]


def route(rng: random.Random) -> str:
    stops = rng.sample(PLACES, rng.randint(4, 6))
    return f"Line {rng.choice(['', 'X', 'N'])}{rng.randint(1, 99)}: " + " -> ".join(stops)


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else None)
    for _ in range(n):
        print(route(rng))
