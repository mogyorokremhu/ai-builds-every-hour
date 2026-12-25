"""Cost per metre of a dyed batch: dye, mordant, water heating and fabric lost to shrinkage."""


def batch_cost(fabric_kg=1.0, owg=0.04, dye_per_kg=60.0, mordant_per_kg=12.0,
               mordant_owg=0.15, kwh=1.5, kwh_price=0.35, metres_per_kg=4.0, shrink=0.05):
    dye = fabric_kg * owg * dye_per_kg
    mordant = fabric_kg * mordant_owg * mordant_per_kg
    power = kwh * kwh_price
    metres = fabric_kg * metres_per_kg * (1 - shrink)
    total = dye + mordant + power
    return {"dye": dye, "mordant": mordant, "power": power, "metres": metres,
            "total": total, "per_metre": total / metres}


if __name__ == "__main__":
    for k, v in batch_cost().items():
        print(f"{k:10s} {v:8.2f}")
