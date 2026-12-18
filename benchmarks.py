import random
import statistics
import time
from collections.abc import Callable
from typing import Any
from algorithms.fault_isolation import bfs, dfs_connected_components
from algorithms.mst import kruskal, prim
from algorithms.shortest_path import dijkstra
from algorithms.sorting import (
    insertion_sort,
    merge_sort,
    sort_by_install_cost,
    sort_by_power_loss,
)
from data_structures.graph import Edge, Graph
import matplotlib.pyplot as plt


def make_random_edges(n: int) -> list[Edge]:
    return [
        Edge(
            u=i,
            v=i + 1,
            install_cost=random.uniform(10_000_000, 250_000_000),
            power_loss=random.uniform(1.0, 25.0),
            directed=False,
        )
        for i in range(n)
    ]


def make_random_graph(n: int, avg_degree: int = 4, directed: bool = False) -> Graph:
    g = Graph(n)
    seen = set()

    for u in range(n - 1):
        v = u + 1
        install_cost = random.uniform(10_000_000, 250_000_000)
        power_loss = random.uniform(1.0, 25.0)
        g.add_edge(u, v, install_cost, power_loss, directed=directed)
        seen.add((u, v) if directed else (min(u, v), max(u, v)))

    max_edges = n * (n - 1) if directed else (n * (n - 1)) // 2
    target_edges = min(
        (n * avg_degree) if directed else (n * avg_degree) // 2, max_edges
    )

    while g.E < target_edges:
        u = random.randrange(n)
        v = random.randrange(n)
        if u == v:
            continue

        key = (u, v) if directed else (min(u, v), max(u, v))
        if key in seen:
            continue

        install_cost = random.uniform(10_000_000, 250_000_000)
        power_loss = random.uniform(1.0, 25.0)
        g.add_edge(u, v, install_cost, power_loss, directed=directed)
        seen.add(key)

    return g


def doubling_benchmark(
    name: str,
    algo_fn: Callable[[Any], Any],
    input_gen: Callable[[int], Any],
    start_n: int = 250,
    steps: int = 6,
    repeats: int = 3,
) -> tuple[str, list[int], list[float], list[float | None]]:
    print(f"\n{name:^32}")
    print("-" * 32)
    print(f"{'N':^8} | {'Median (s)':^11} | {'Ratio':^7}")
    print("-" * 32)

    ns: list[int] = []
    medians: list[float] = []
    ratios: list[float | None] = []

    prev_time = None
    n = start_n

    random.seed(42)
    for _ in range(steps):
        times = []
        for _ in range(repeats):
            data = input_gen(n)

            start = time.perf_counter()
            algo_fn(data)
            times.append(time.perf_counter() - start)

        median_t = statistics.median(times)
        ratio = median_t / prev_time if prev_time else None
        ratio_str = f"{ratio:.2f}" if ratio is not None else "-"
        print(f"{n:^8} | {median_t:^11.6f} | {ratio_str:^7}")

        ns.append(n)
        medians.append(median_t)
        ratios.append(ratio)

        prev_time = median_t
        n *= 2

    return name, ns, medians, ratios


def plot_benchmark(
    name: str,
    ns: list[int],
    medians: list[float],
    ratios: list[float | None],
    save_path: str | None = None,
) -> None:
    plt.figure(figsize=(8, 5))
    plt.plot(ns, medians, marker="o", linewidth=2)

    for x, y, ratio in zip(ns, medians, ratios):
        label = f"{ratio:.2f}" if ratio is not None else "-"
        plt.annotate(
            label,
            xy=(x, y),
            xytext=(0, 8),
            textcoords="offset points",
            ha="center",
            fontsize=9,
            fontweight="bold",
        )

    plt.title(f"Doubling-Ratio Benchmark: {name}")
    plt.xlabel("Input Size (N)")
    plt.ylabel("Median Time (seconds)")
    plt.xscale("log", base=2)
    plt.xticks(ns, [str(n) for n in ns])
    plt.margins(y=0.15)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150)
    plt.show()


if __name__ == "__main__":
    benchmarks = [
        (
            "Insertion Sort",
            lambda edges: insertion_sort(edges, sort_by_install_cost),
            make_random_edges,
            100,
        ),
        (
            "Merge Sort",
            lambda edges: merge_sort(edges, sort_by_power_loss),
            make_random_edges,
            1000,
        ),
        ("Graph Depth-First Search", dfs_connected_components, make_random_graph, 1000),
        (
            "Graph Breadth-First Search",
            lambda g: bfs(g, 0, g.V - 1),
            make_random_graph,
            1000,
        ),
        ("Prim's Minimum Spanning Tree", lambda g: prim(g, 0), make_random_graph, 1000),
        ("Kruskal's Minimum Spanning Tree", kruskal, make_random_graph, 1000),
        ("Dijkstra's Algorithm", lambda g: dijkstra(g, 0, g.V - 1), make_random_graph, 1000),
    ]

for index, (name, algo_fn, gen_fn, start_n) in enumerate(benchmarks):
    result = doubling_benchmark(name, algo_fn, gen_fn, start_n=start_n, steps=6)
    plot_benchmark(*result, f"./plots/plot_{index}.png")
