import csv
import math
import time

import plotly.graph_objects as go
import streamlit as st

from data_structures.graph import Graph
from data_structures.hash_table import HashTable
from algorithms.mst import prim, kruskal
from algorithms.shortest_path import dijkstra
from algorithms.fault_isolation import bfs, simulate_fault
from algorithms.sorting import merge_sort, insertion_sort, sort_by_install_cost, sort_by_power_loss

AMBER, CYAN, GREEN, RED, DIM, TEXT = "#FFC145", "#2DD4FF", "#3DF5A7", "#FF4D6D", "#263759", "#EEF3FF"
MODES = ["Network", "Backbone (MST)", "Routing", "Fault simulator", "Cable sorting"]

st.set_page_config(page_title="Power Grid Designer", page_icon="⚡", layout="wide")
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Barlow:wght@400;600;800&display=swap');
h1, h2, h3, p, label, button {font-family:'Barlow',sans-serif !important}
.stApp {background:radial-gradient(circle at 70% 0%, #17264A 0%, #0A0F1E 55%)}
[data-testid="stSidebar"] {background:#0D1426; border-right:1px solid #263759}
.block-container {padding-top:2.5rem; max-width:1500px}
h1 {font-weight:800; margin-bottom:1rem}
[data-testid="stMetric"] {background:#121A30; border:1px solid #263759; border-left:4px solid #2DD4FF; border-radius:12px; padding:.8rem 1rem}
[data-testid="stMetricValue"] {color:#FFC145}
[data-testid="stPlotlyChart"] {border:1px solid #263759; border-radius:16px; overflow:hidden}
[data-testid="stSidebar"] [role="radiogroup"] label {width:100%; background:#121A30; border:1px solid #263759; border-radius:10px; padding:.45rem .7rem}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {border-color:#FFC145; background:#2A2A33}
.row {display:flex; justify-content:space-between; font-size:.85rem; margin-top:.55rem}
.row small {color:#8393B5}
.bar {height:5px; border-radius:3px; background:linear-gradient(90deg,#2DD4FF,#3DF5A7)}
.dot {display:inline-block; width:10px; height:10px; border-radius:50%; margin:0 5px 0 12px}
</style>""", unsafe_allow_html=True)


@st.cache_resource
def load_grid_data(sub_path, cable_path):
    subs, index = [], HashTable(capacity=16)
    with open(sub_path, encoding="utf-8") as f:
        for i, row in enumerate(csv.DictReader(f)):
            name = row["name"].strip()
            subs.append({"name": name, "mw": float(row["capacity_mw"])})
            index.insert(name, i)
    graph = Graph(len(subs))
    with open(cable_path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            u, v = index.get(row["src"].strip()), index.get(row["dest"].strip())
            if u is not None and v is not None:
                graph.add_edge(u, v, float(row["install_cost"]), float(row["power_loss"]), directed=False)
    return graph, subs


try:
    graph, subs = load_grid_data("data/substations.csv", "data/cables.csv")
except FileNotFoundError:
    try:
        graph, subs = load_grid_data("substations.csv", "cables.csv")
    except FileNotFoundError as e:
        st.error(f"Could not find CSV files: {e}")
        st.stop()

n = graph.V
names = [s["name"] for s in subs]
edges = list(graph.all_edges)
gens = [i for i, s in enumerate(subs) if s["mw"] >= 1200]
pos = [(math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n)) for i in range(n)]
cable_name = lambda k: f"{names[edges[k].u]} ↔ {names[edges[k].v]}"

# Keep selections alive when switching views
ss = st.session_state
for key, default in {"src": min(2, n - 1), "dst": min(1, n - 1), "cut": 0, "pick": "src"}.items():
    ss[key] = ss.get(key, default)


def on_click():
    """Clicking a substation or cable on the map drives the current view."""
    points = ss["map"]["selection"]["points"]
    if not points or "customdata" not in points[0]:
        return
    data = points[0]["customdata"]
    kind, i = data[0], int(data[1])
    if kind == "cable" and ss.mode == "Fault simulator":
        ss.cut = i
    elif kind == "node" and ss.mode == "Routing":
        ss[ss.pick] = i
        ss.pick = "dst" if ss.pick == "src" else "src"


def path_pairs(path):
    return {frozenset(p) for p in zip(path, path[1:])}


def grid_map(on=(), cut=None, dead=(), route=None):
    on, dead = set(on), set(dead)
    fig = go.Figure()
    mids = []
    for k, e in enumerate(edges):
        (x0, y0), (x1, y1) = pos[e.u], pos[e.v]
        active = frozenset((e.u, e.v)) in on
        color, width, dash = (GREEN, 6, "solid") if active else (DIM, 2, "solid")
        if k == cut:
            color, width, dash = RED, 5, "dash"
        if active or k == cut:
            fig.add_scatter(x=[x0, x1], y=[y0, y1], mode="lines", hoverinfo="skip", opacity=.22,
                            line=dict(color=color, width=width + 12))
        fig.add_scatter(x=[x0, x1], y=[y0, y1], mode="lines", hoverinfo="skip",
                        line=dict(color=color, width=width, dash=dash))
        # off-center so crossing diagonals don't hide each other's handles
        mids.append((x0 + .42 * (x1 - x0), y0 + .42 * (y1 - y0)))
    fig.add_scatter(
        x=[m[0] for m in mids], y=[m[1] for m in mids], mode="markers",
        marker=dict(symbol="diamond", size=11, color=[RED if k == cut else "#7C93B5" for k in range(len(edges))]),
        customdata=[["cable", k] for k in range(len(edges))],
        hovertext=[f"<b>{cable_name(k)}</b><br>Cost ${e.install_cost:,.0f}<br>Loss {e.power_loss:.2f}%"
                   for k, e in enumerate(edges)], hoverinfo="text")
    fig.add_scatter(
        x=[p[0] for p in pos], y=[p[1] for p in pos], mode="markers+text",
        text=names, textfont=dict(color=TEXT, size=11),
        textposition=["top center" if y >= 0 else "bottom center" for _, y in pos],
        marker=dict(size=[24 + s["mw"] / 100 for s in subs], line=dict(color=TEXT, width=2),
                    color=[RED if i in dead else AMBER if i in gens else CYAN for i in range(n)]),
        customdata=[["node", i] for i in range(n)],
        hovertext=[f"<b>{s['name']}</b><br>{s['mw']:,.0f} MW<br>"
                   f"{sum(i in (e.u, e.v) for e in edges)} cables" for i, s in enumerate(subs)],
        hoverinfo="text")

    if route and len(route) > 1:  # animated power pulse along the route
        steps = [(pos[a][0] + (pos[b][0] - pos[a][0]) * t / 15, pos[a][1] + (pos[b][1] - pos[a][1]) * t / 15)
                 for a, b in zip(route, route[1:]) for t in range(16)]
        pulse = len(fig.data)
        fig.add_scatter(x=[steps[0][0]], y=[steps[0][1]], mode="markers", hoverinfo="skip",
                        marker=dict(size=20, color="white", line=dict(color=GREEN, width=6)))
        fig.frames = [go.Frame(data=[go.Scatter(x=[x], y=[y])], traces=[pulse]) for x, y in steps]
        fig.update_layout(updatemenus=[dict(
            type="buttons", x=0, y=0, xanchor="left", bgcolor=AMBER, font=dict(color="#0E1A2B"),
            buttons=[dict(label="▶ Send power", method="animate",
                          args=[None, {"frame": {"duration": 35, "redraw": False},
                                       "transition": {"duration": 0}, "mode": "immediate"}])])])

    fig.update_layout(height=570, showlegend=False, margin=dict(l=10, r=10, t=10, b=10),
                      paper_bgcolor="#0E1630", plot_bgcolor="#0E1630", dragmode="pan",
                      clickmode="event+select", hoverlabel=dict(font_size=14))
    fig.update_xaxes(visible=False, range=[-1.4, 1.4])
    fig.update_yaxes(visible=False, range=[-1.35, 1.35])
    st.plotly_chart(fig, use_container_width=True, key="map", on_select=on_click,
                    selection_mode="points", config={"scrollZoom": True, "displaylogo": False})


def cable_table(ids):
    st.dataframe([{"Cable": cable_name(k), "Cost ($)": edges[k].install_cost,
                   "Loss (%)": edges[k].power_loss} for k in ids],
                 use_container_width=True, hide_index=True)


def measure(fn, runs=100):
    """Fastest run time of fn in microseconds."""
    best = float("inf")
    for _ in range(runs):
        start = time.perf_counter()
        fn()
        best = min(best, time.perf_counter() - start)
    return best * 1e6


@st.cache_data
def benchmark(src, dst, cut):
    e = edges[cut]
    jobs = [
        ("Prim", "O(E log V)", lambda: prim(graph, 0)),
        ("Kruskal", "O(E log E)", lambda: kruskal(graph)),
        ("Dijkstra", "O((V+E) log V)", lambda: dijkstra(graph, src, dst)),
        ("BFS", "O(V+E)", lambda: bfs(graph, src, dst)),
        ("Fault check (DFS)", "O(V+E)", lambda: simulate_fault(graph, gens, e.u, e.v)),
        ("Merge sort", "O(E log E)", lambda: merge_sort(edges.copy(), compare=sort_by_install_cost, asc=True)),
        ("Insertion sort", "O(E²)", lambda: insertion_sort(edges.copy(), compare=sort_by_install_cost, asc=True)),
    ]
    return [(name, big_o, measure(fn)) for name, big_o, fn in jobs]


@st.cache_data
def resilience():
    safe = sum(not simulate_fault(graph, gens, e.u, e.v)["isolated_substations"] for e in edges)
    return safe / max(len(edges), 1)


with st.sidebar:
    st.header("⚡ Grid control")
    mode = st.radio("View", MODES, key="mode", label_visibility="collapsed")
    st.markdown("".join(f'<span class="dot" style="background:{c}"></span>{t}' for c, t in
                        [(AMBER, "Generation"), (CYAN, "Distribution"), (GREEN, "Active"), (RED, "Fault")]),
                unsafe_allow_html=True)
    st.subheader("Grid health")
    score = resilience()
    st.progress(score, text=f"{score:.0%} of single cable faults cause no blackout")
    st.subheader("⏱ Algorithm speed")
    times = benchmark(ss.src, ss.dst, ss.cut)
    slowest = max(t for *_, t in times) or 1
    st.markdown("".join(
        f'<div class="row"><span>{name} <small>{big_o}</small></span><b>{t:,.1f} µs</b></div>'
        f'<div class="bar" style="width:{max(t / slowest * 100, 3):.0f}%"></div>'
        for name, big_o, t in times), unsafe_allow_html=True)
    st.caption("Fastest of 100 runs, measured with time.perf_counter.")
    if st.button("Measure again", use_container_width=True):
        benchmark.clear()
        st.rerun()

st.title("Power Grid Designer")
for col, (label, value) in zip(st.columns(4), [
        ("Substations", n), ("Cables", len(edges)),
        ("Total capacity", f"{sum(s['mw'] for s in subs):,.0f} MW"), ("Generation hubs", len(gens))]):
    col.metric(label, value)

if mode == "Cable sorting":
    a, b, c = st.columns(3)
    by = a.selectbox("Sort by", ["Installation cost", "Power loss"])
    algo = b.selectbox("Algorithm", ["Merge sort", "Insertion sort"])
    asc = c.radio("Order", ["Ascending", "Descending"], horizontal=True) == "Ascending"
    by_cost = by == "Installation cost"
    sorter = merge_sort if algo == "Merge sort" else insertion_sort
    t0 = time.perf_counter()
    result = sorter(edges.copy(), compare=sort_by_install_cost if by_cost else sort_by_power_loss, asc=asc)
    st.caption(f"{algo} sorted {len(result)} cables in {(time.perf_counter() - t0) * 1000:.4f} ms")
    labels = [f"{names[e.u]} ↔ {names[e.v]}" for e in result]
    fig = go.Figure(go.Bar(x=labels, y=[e.install_cost if by_cost else e.power_loss for e in result],
                           marker_color=AMBER if by_cost else CYAN))
    fig.update_layout(height=450, template="plotly_dark", paper_bgcolor="#0E1630",
                      plot_bgcolor="#0E1630", yaxis_title=by)
    st.plotly_chart(fig, use_container_width=True)
else:
    main, side = st.columns([2.3, 1])

    if mode == "Network":
        with side:
            st.subheader("Substations")
            st.dataframe([{"Name": s["name"], "MW": s["mw"]} for s in subs],
                         use_container_width=True, hide_index=True)
            st.caption("Hover for details, scroll to zoom, drag to pan.")
        with main:
            grid_map()

    elif mode == "Backbone (MST)":
        with side:
            algo = st.radio("Algorithm", ["Prim", "Kruskal"], horizontal=True)
            res = prim(graph, 0) if algo == "Prim" else kruskal(graph)
            chosen = []
            if res is None:
                st.error("The grid is disconnected, so no spanning tree exists.")
            else:
                cost, tree = res
                pairs = {frozenset((e.u, e.v)) for e in tree}
                chosen = [k for k, e in enumerate(edges) if frozenset((e.u, e.v)) in pairs]
                saved = sum(e.install_cost for e in edges) - cost
                st.metric("Minimum cost", f"${cost:,.0f}")
                st.metric("Saved vs. building every cable", f"${saved:,.0f}")
                step = st.slider("Build the tree cable by cable", 0, len(tree), len(tree))
        with main:
            grid_map(on={frozenset((e.u, e.v)) for e in tree[:step]} if res else ())
        if chosen:
            cable_table(chosen)

    elif mode == "Routing":
        with side:
            st.selectbox("Source", range(n), format_func=names.__getitem__, key="src")
            st.selectbox("Target", range(n), format_func=names.__getitem__, key="dst")
            st.caption(f"Or click a substation on the map to set the {'source' if ss.pick == 'src' else 'target'}.")
            by = st.radio("Optimize for", ["Lowest loss (Dijkstra)", "Fewest hops (BFS)"])
            path = None
            if ss.src == ss.dst:
                st.warning("Pick two different substations.")
            else:
                best = dijkstra(graph, ss.src, ss.dst)
                hop_path, hops = bfs(graph, ss.src, ss.dst)
                if best is None or hops == -1:
                    st.error("No path between these substations.")
                else:
                    path = best[1] if by.startswith("Lowest") else hop_path
                    st.metric("Lowest possible loss", f"{best[0]:.2f}%")
                    st.metric("Fewest possible hops", hops)
                    st.success(" ➔ ".join(names[i] for i in path))
        with main:
            grid_map(on=path_pairs(path) if path else (), route=path)

    else:
        with side:
            st.selectbox("Cable to disconnect", range(len(edges)), format_func=cable_name, key="cut")
            st.caption("Or click a diamond ◆ on the map to cut that cable.")
            e = edges[ss.cut]
            report = simulate_fault(graph, gens, e.u, e.v)
            alt, hops = bfs(graph, e.u, e.v, disabled_edge=(e.u, e.v))
            dead = report["isolated_substations"]
            st.metric("Capacity cut off", f"{sum(subs[i]['mw'] for i in dead):,.0f} MW")
            st.metric("Grid partitions", report["total_components"])
            if dead:
                st.error("Blackout: " + ", ".join(names[i] for i in dead))
            else:
                st.success("Every substation is still powered.")
            if hops != -1:
                st.info("Backup: " + " ➔ ".join(names[i] for i in alt))
            else:
                st.warning("No backup path for this cable.")
        with main:
            grid_map(on=path_pairs(alt) if hops != -1 else (), cut=ss.cut, dead=dead,
                     route=alt if hops != -1 else None)
        if st.toggle("Scan every cable for weak points"):
            rows = []
            for k, c in enumerate(edges):
                r = simulate_fault(graph, gens, c.u, c.v)
                lost = sum(subs[i]["mw"] for i in r["isolated_substations"])
                backup = bfs(graph, c.u, c.v, disabled_edge=(c.u, c.v))[1] != -1
                rows.append({"Cable": cable_name(k), "MW lost": lost, "Has backup": backup})
            st.dataframe(sorted(rows, key=lambda r: (-r["MW lost"], r["Has backup"])),
                         use_container_width=True, hide_index=True)
