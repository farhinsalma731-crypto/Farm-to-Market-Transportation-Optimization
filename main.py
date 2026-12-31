"""Farm to Market Transportation Optimization - run: python main.py"""
import argparse
import csv
import os
import sys

import matplotlib

from src.data import generate_problem
from src.solver import baseline_routes, optimize, total_cost, route_distance

OUT = "outputs"


def main():
    parser = argparse.ArgumentParser(description="Farm to Market route optimization")
    parser.add_argument("--no-show", action="store_true", help="save images only, do not open map windows")
    parser.add_argument("--farms", type=int, default=25, help="number of farms (default 25)")
    parser.add_argument("--capacity", type=float, default=2000, help="truck capacity in kg")
    parser.add_argument("--seed", type=int, default=42, help="random seed")
    args = parser.parse_args()
    show = not args.no_show
    if not show:
        matplotlib.use("Agg")
    from src.visualize import plot_routes
    import matplotlib.pyplot as plt

    os.makedirs(OUT, exist_ok=True)
    problem = generate_problem(n_farms=args.farms, truck_capacity=args.capacity, seed=args.seed)

    base = baseline_routes(problem)
    opt = optimize(problem)
    base_cost, base_km = total_cost(base, problem)
    opt_cost, opt_km = total_cost(opt, problem)

    print("=== Farm to Market Transportation Optimization ===")
    print(f"Farms: {len(problem.names) - 1} | Truck capacity: {problem.truck_capacity:.0f} kg "
          f"| Total produce: {problem.supply.sum():.0f} kg\n")
    print(f"{'Plan':<12}{'Trucks':>8}{'Distance (km)':>16}{'Cost (Rs)':>14}")
    print(f"{'Baseline':<12}{len(base):>8}{base_km:>16.1f}{base_cost:>14,.0f}")
    print(f"{'Optimized':<12}{len(opt):>8}{opt_km:>16.1f}{opt_cost:>14,.0f}")
    saving = 100 * (base_cost - opt_cost) / base_cost
    print(f"\nCost saving: {saving:.1f}%  |  Distance saving: "
          f"{100 * (base_km - opt_km) / base_km:.1f}%\n")

    rows = []
    for k, r in enumerate(opt, 1):
        stops = " -> ".join(["Market"] + [problem.names[i] for i in r] + ["Market"])
        load = problem.supply[r].sum()
        km = route_distance(r, problem.dist)
        print(f"Truck {k}: load {load:.0f} kg, {km:.1f} km\n   {stops}")
        rows.append([k, round(load), round(km, 1), stops])

    with open(f"{OUT}/optimized_routes.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["truck", "load_kg", "distance_km", "route"])
        w.writerows(rows)
    plot_routes(problem, base, f"Baseline: {len(base)} trucks, {base_km:.0f} km",
                f"{OUT}/baseline_routes.png", show=show)
    plot_routes(problem, opt, f"Optimized: {len(opt)} trucks, {opt_km:.0f} km",
                f"{OUT}/optimized_routes.png", show=show)
    print(f"\nSaved results to ./{OUT}/")
    if show:
        print("Close the map windows to finish.")
        plt.show()


if __name__ == "__main__":
    main()
