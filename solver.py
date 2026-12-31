"""Routing algorithms: baseline, Clarke-Wright savings, 2-opt improvement."""


def route_distance(route, dist):
    """Route is a list of farm indices; truck starts and ends at market (0)."""
    path = [0] + route + [0]
    return sum(dist[a][b] for a, b in zip(path[:-1], path[1:]))


def total_cost(routes, problem):
    km = sum(route_distance(r, problem.dist) for r in routes)
    return km * problem.cost_per_km + len(routes) * problem.fixed_cost, km


def baseline_routes(problem):
    """Naive plan: one truck per farm."""
    return [[i] for i in range(1, len(problem.names))]


def savings_routes(problem):
    """Clarke-Wright savings heuristic respecting truck capacity."""
    n = len(problem.names)
    d, q, cap = problem.dist, problem.supply, problem.truck_capacity
    routes = {i: [i] for i in range(1, n)}
    where = {i: i for i in range(1, n)}
    load = {i: q[i] for i in range(1, n)}
    savings = sorted(((d[0][i] + d[0][j] - d[i][j], i, j)
                      for i in range(1, n) for j in range(i + 1, n)), reverse=True)
    for s, i, j in savings:
        if s <= 0:
            break
        ri, rj = where[i], where[j]
        if ri == rj or load[ri] + load[rj] > cap:
            continue
        a, b = routes[ri], routes[rj]
        if a[-1] == i and b[0] == j:
            merged = a + b
        elif a[0] == i and b[-1] == j:
            merged = b + a
        elif a[0] == i and b[0] == j:
            merged = a[::-1] + b
        elif a[-1] == i and b[-1] == j:
            merged = a + b[::-1]
        else:
            continue
        routes[ri] = merged
        load[ri] += load[rj]
        for node in b:
            where[node] = ri
        del routes[rj], load[rj]
    return list(routes.values())


def two_opt(route, dist):
    """Improve a single route by reversing segments while it shortens."""
    best = route[:]
    improved = True
    while improved:
        improved = False
        for i in range(len(best) - 1):
            for j in range(i + 1, len(best)):
                cand = best[:i] + best[i:j + 1][::-1] + best[j + 1:]
                if route_distance(cand, dist) < route_distance(best, dist) - 1e-9:
                    best, improved = cand, True
    return best


def optimize(problem):
    return [two_opt(r, problem.dist) for r in savings_routes(problem)]
