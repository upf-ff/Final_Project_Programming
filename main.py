from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.ticker import PercentFormatter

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


def run_market(seed=SEED, *, bid_fraction=1.0):
    """Run the simulation and return the city, monthly shares, and sales."""
    city = City(CITY_SIZE, AREA_RATES, seed=seed, bid_fraction=bid_fraction)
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

AREA_COLORS = {
    0: "#147d75",
    1: "#bc5942",
    2: "#3859a3",
    3: "#986221",
}
AREA_NAMES = {
    0: "Inferior izquierda",
    1: "Inferior derecha",
    2: "Superior izquierda",
    3: "Superior derecha",
}


def plot_wealth(rows):
    """Save one bar per host, ordered by final wealth."""
    ordered_rows = sorted(rows, key=lambda row: row["wealth"])
    ranks = range(1, len(ordered_rows) + 1)
    wealth_in_millions = [row["wealth"] / 1_000_000 for row in ordered_rows]
    colors = [AREA_COLORS[row["area"]] for row in ordered_rows]

    fig, ax = plt.subplots(figsize=(11, 5), layout="constrained")
    ax.bar(ranks, wealth_in_millions, color=colors)
    ax.set_title("Riqueza final de los anfitriones tras 180 meses")
    ax.set_xlabel("Posición por riqueza, de menor a mayor")
    ax.set_ylabel("Riqueza (millones de unidades monetarias)")

    legend = [
        Patch(color=AREA_COLORS[area], label=f"{area} · {name}")
        for area, name in AREA_NAMES.items()
    ]
    ax.legend(handles=legend, title="Área de origen")

    fig.savefig(REPORTS / "graph1.png", dpi=180)
    plt.close(fig)


def plot_concentration(shares, filename, scenario, color):
    """Save the monthly share of listings held by the ten largest hosts."""
    months = range(len(shares))

    fig, ax = plt.subplots(figsize=(10, 5), layout="constrained")
    ax.plot(months, shares, color=color, linewidth=2)
    ax.set_title(f"Cuota de los diez mayores anfitriones · {scenario}")
    ax.set_xlabel("Mes")
    ax.set_ylabel("Porcentaje de alojamientos")
    ax.set_xlim(0, MONTHS)
    ax.set_ylim(0, 1)
    ax.set_xticks(range(0, MONTHS + 1, 30))
    ax.yaxis.set_major_formatter(PercentFormatter(xmax=1))
    ax.grid(axis="y", alpha=0.25)

    fig.savefig(REPORTS / filename, dpi=180)
    plt.close(fig)
def main():
    REPORTS.mkdir(exist_ok=True)

    city, shares, total_sales = run_market()
    rows = wealth_rows(city)

    plot_wealth(rows)
    plot_concentration(shares, "graph2_v0.png", "regla original", "#3859a3")

    print(f"Mes final: {city.step}")
    print(f"Anfitriones con riqueza calculada: {len(rows)}")
    print(f"Ventas completadas: {total_sales}")
    print(f"Cuota de los 10 mayores al inicio: {shares[0]:.0%}")
    print(f"Cuota de los 10 mayores al final: {shares[-1]:.0%}")

    _, modified_shares, modified_sales = run_market(bid_fraction=0.5)

    plot_concentration(
        modified_shares, "graph2_v1.png", "regla modificada", "#147d75"
    )

    print(f"Ventas con la regla modificada: {modified_sales}")
    print(f"Cuota final con la regla modificada: {modified_shares[-1]:.0%}")


if __name__ == "__main__":
    main()
