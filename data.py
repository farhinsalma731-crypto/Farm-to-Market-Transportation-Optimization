"""Problem data: farms (pickup points) and one market (depot)."""
from dataclasses import dataclass
import numpy as np


@dataclass
class Problem:
    names: list            # index 0 = market, 1..n = farms
    coords: np.ndarray     # (n+1, 2) in km
    supply: np.ndarray     # kg of produce per node (market = 0)
    truck_capacity: float  # kg
    cost_per_km: float     # fuel + maintenance
    fixed_cost: float      # driver + dispatch cost per truck used
    dist: np.ndarray       # (n+1, n+1) distance matrix in km


def build_distance_matrix(coords):
    diff = coords[:, None, :] - coords[None, :, :]
    return np.sqrt((diff ** 2).sum(axis=2))


def generate_problem(n_farms=25, truck_capacity=2000, cost_per_km=18.0,
                     fixed_cost=500.0, seed=42):
    rng = np.random.default_rng(seed)
    market = np.array([[50.0, 50.0]])
    farms = rng.uniform(0, 100, size=(n_farms, 2))
    coords = np.vstack([market, farms])
    supply = np.concatenate([[0], rng.integers(150, 900, size=n_farms)]).astype(float)
    names = ["Market"] + [f"Farm {i}" for i in range(1, n_farms + 1)]
    return Problem(names, coords, supply, truck_capacity, cost_per_km,
                   fixed_cost, build_distance_matrix(coords))
