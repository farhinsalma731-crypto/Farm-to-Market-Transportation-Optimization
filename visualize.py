"""Plot routes and save to a PNG."""
import matplotlib.pyplot as plt


def plot_routes(problem, routes, title, path, show=False):
    fig, ax = plt.subplots(figsize=(8, 8))
    cmap = plt.get_cmap("tab10")
    for k, r in enumerate(routes):
        pts = problem.coords[[0] + r + [0]]
        ax.plot(pts[:, 0], pts[:, 1], "-o", color=cmap(k % 10), lw=1.8, ms=5,
                label=f"Truck {k + 1} ({problem.supply[r].sum():.0f} kg)")
    ax.scatter(*problem.coords[0], marker="*", s=350, c="red", zorder=5, label="Market")
    for i in range(1, len(problem.names)):
        ax.annotate(str(i), problem.coords[i], textcoords="offset points",
                    xytext=(4, 4), fontsize=7)
    ax.set_title(title)
    ax.set_xlabel("km")
    ax.set_ylabel("km")
    ax.legend(fontsize=8, loc="upper left", bbox_to_anchor=(1.01, 1))
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    if not show:
        plt.close(fig)
