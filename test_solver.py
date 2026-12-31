import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from src.data import generate_problem
from src.solver import baseline_routes, optimize, total_cost


def test_all_farms_visited_once():
    p = generate_problem(seed=1)
    routes = optimize(p)
    visited = sorted(i for r in routes for i in r)
    assert visited == list(range(1, len(p.names)))


def test_capacity_respected():
    p = generate_problem(seed=1)
    for r in optimize(p):
        assert p.supply[r].sum() <= p.truck_capacity


def test_optimized_cheaper_than_baseline():
    p = generate_problem(seed=1)
    assert total_cost(optimize(p), p)[0] < total_cost(baseline_routes(p), p)[0]
