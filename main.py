from pathlib import Path

from final_project.city import City


AREA_RATES = {
    0: (100, 200),
    1: (50, 250),
    2: (250, 350),
    3: (150, 450),
}
CITY_SIZE = 10
MONTHS = 180
SEED = 42
REPORTS = Path(__file__).resolve().parent / "reports"


def top_ten_share(city):
    """Return the share of listings held by the ten largest hosts."""
    holdings = sorted((len(host.assets) for host in city.hosts), reverse=True)
    return sum(holdings[:10]) / len(city.places)


def run_market(seed=SEED):
    """Run the simulation and return the city, monthly shares, and sales."""
    city = City(CITY_SIZE, AREA_RATES, seed=seed)
    city.initialize()

    shares = [top_ten_share(city)]
    total_sales = 0

    for _ in range(MONTHS):
        transactions = city.iterate()
        total_sales += len(transactions)
        shares.append(top_ten_share(city))

    return city, shares, total_sales


def host_wealth(city, host):
    """Add a host's cash to the latest recorded prices of their listings."""
    wealth = host.profits
    for place_id in host.assets:
        wealth += city.places[place_id].latest_price
    return wealth


def wealth_rows(city):
    """Return the ID, area of origin, and final wealth of each host."""
    rows = []
    for host in city.hosts:
        rows.append({
            "host_id": host.host_id,
            "area": host.area,
            "wealth": host_wealth(city, host),
        })
    return rows


def main():
    REPORTS.mkdir(exist_ok=True)

    city, shares, total_sales = run_market()
    rows = wealth_rows(city)

    print(f"Mes final: {city.step}")
    print(f"Anfitriones con riqueza calculada: {len(rows)}")
    print(f"Ventas completadas: {total_sales}")
    print(f"Cuota de los 10 mayores al inicio: {shares[0]:.0%}")
    print(f"Cuota de los 10 mayores al final: {shares[-1]:.0%}")


if __name__ == "__main__":
    main()
