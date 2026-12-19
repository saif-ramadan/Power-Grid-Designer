# ⚡ Power Grid Designer

**Course:** ELE331 — Algorithms and Data Structure | **Instructor:** Dr. Abdelhamid Attaby  
**Institution:** Benha University — Faculty of Engineering at Shoubra (Computer Engineering Division)

---

## 1. Project Concept
**Power Grid Designer** is a Python-based electrical transmission network simulator and optimizer. It models generation plants and Substations as graph vertices, high-voltage transmission feeders as **directed weighted edges**, and local distribution lines as **undirected weighted edges**.

In strict compliance with ELE331 guidelines, all core data structures and algorithms are implemented **100% from scratch** without relying on built-in high-level collections (`dict`, `set`, `heapq`, `deque`, or `.sort()`).

---

## 2. Core System Capabilities
The system is available through an interactive **Streamlit web application**, and delivers four engineering functions:
1. **Substation Lookup & Ordered Reports:** Instant station search by name ($O(1)$ avg via Hash Table), range/ordered queries via Binary Search Tree (Symbol Table), and sorted capacity/cost reports.
2. **Minimum-Cost Grid (MST):** Selects the cheapest subset of cables to connect all substations without cycles using **Prim's Algorithm** and **Kruskal's Algorithm**.
3. **Cheapest Supply Path (Shortest Path):** Computes the route with minimal energy dissipation (`power_loss`) along directed/undirected feeders using **Dijkstra's Algorithm**.
4. **Fault Isolation (Connected Components):** Dynamically removes damaged cables or stations and detects isolated regions experiencing blackouts via **DFS & BFS**.

---

## 3. Dual-Weight Dataset Design (`data/`)
Each cable in `cables.csv` carries two distinct weights to reflect real-world power engineering trade-offs:
* **`install_cost`:** Upfront trenching and installation cost — optimized by **Prim's & Kruskal's Algorithms (MST)**.
* **`power_loss`:** Resistive energy loss during transmission — optimized by **Dijkstra's Algorithm**.

---

## 4. Architecture: Algorithms & Custom Data Structures

| Feature / Module | Algorithm | Custom Data Structures (From Scratch) | Time Complexity |
| :--- | :--- | :--- | :--- |
| **Station Lookup** | Modular Hashing | `HashTable` (Separate Chaining) | $O(1)$ avg |
| **Ordered Queries** | Tree Search & Traversal | `BST` (Symbol Table) | $O(\log N)$ avg |
| **Min-Cost Grid** | Prim's & Kruskal's (MST) | `Graph` + `MinHeap` + `UnionFind` | $O(E \log V)$ |
| **Cheapest Supply Path** | Dijkstra's Algorithm | `Graph` (Directed/Undirected) + `MinHeap` | $O((V + E) \log V)$ |
| **Fault Isolation** | DFS & BFS (Components) | `Graph` + `Stack` / `Queue` + Visited Array | $O(V + E)$ |
| **Grid Reporting** | Mergesort & Elementary Sorts | Primitive Arrays | $O(N \log N)$ |
| **Performance Analysis** | Doubling-Ratio Benchmarks | Synthetic Graphs with increasing input sizes | Empirical |

---

## 5. Setup & Run

**Requirements:** Python 3.10+ and `pip`. The algorithms and data structures use only the Python standard library; Streamlit is needed only for the web UI.

```bash
# 1. Clone the repository
git clone <repository-url>
cd Power-Grid-Designer

# 2. (Optional) create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install the UI dependencies
pip install -r requirements.txt

# 4a. Launch the Streamlit web app
python -m streamlit run main.py

# 4. Run the doubling-ratio benchmarks
python benchmarks.py
```

---

## 6. Demo Walkthrough (Streamlit)

### 6.1 Grid controls & setup
The sidebar selects the operation (**Network, Backbone (MST), Routing, Fault simulator, Cable sorting**), shows grid health (percentage of single-cable faults that cause a blackout) and live algorithm timings. The top cards summarize substations, cables, total capacity and generation hubs.

![Streamlit controls and grid setup](screenshots/01_controls_and_grid.png)

### 6.2 Network topology
Interactive graph of the 10-substation grid: gold nodes are generation plants, blue nodes are distribution substations.

![Network topology](screenshots/02_network_topology.png)

### 6.3 Minimum-cost backbone: Prim vs. Kruskal
Both algorithms select the same total installation cost on the same grid. The slider builds the tree cable by cable.

| Prim's Algorithm | Kruskal's Algorithm |
| :---: | :---: |
| ![Prim MST](screenshots/03_prim_mst.png) | ![Kruskal MST](screenshots/04_kruskal_mst.png) |

### 6.4 Routing & fault isolation
Dijkstra finds the minimum **power-loss** path between two stations; the fault simulator removes cables and uses DFS/BFS to flag isolated regions.

| Dijkstra routing | Fault isolation (DFS/BFS) |
| :---: | :---: |
| ![Dijkstra routing](screenshots/05_dijkstra_routing.png) | ![Fault isolation](screenshots/06_fault_isolation.png) |

### 6.5 Cable sorting
Cables ordered by installation cost (feeds Kruskal) and by power loss, using the team's Mergesort.

| By installation cost | By power loss |
| :---: | :---: |
| ![Sorting by installation cost](screenshots/07_sorting_install_cost.png) | ![Sorting by power loss](screenshots/08_sorting_power_loss.png) |

---

## 7. Tested Edge Cases
* **Disconnected graphs:** Prim and Kruskal return None when a spanning tree cannot be formed; fault isolation identifies all connected components.
* **Same source & target:** Dijkstra returns a zero-loss trivial route.
* **Unreachable target:** Dijkstra returns no path.
* **Cascading cable cuts:** sequential removals update the isolated regions after each cut.
* **Directed vs. undirected edges:** asymmetric Dijkstra vs. undirected MST.
* **Invalid vertex input, equal edge weights, empty / single-vertex graphs:** handled safely.


---

## 8. Team Workload & Development Milestones

| Member Name | Assigned Components | Target Milestone |
| :--- | :--- | :--- |
| **Saif Ramadan** | `Stack` & `Queue`, `Graph` (Directed/Undirected), `Fault Isolation` (DFS/BFS), CLI & Streamlit Integration | M2 & M3 |
| **Nada Refaat** | `MinHeap` (Priority Queue), `UnionFind`, `MST` (Prim & Kruskal), `Dijkstra's Shortest Path` | M2 & M3 |
| **Hesham AbdElkhalek** | `HashTable`, `BST` (Symbol Table), `Sorting` (Mergesort/Insertion), `Doubling-Ratio Benchmarks` | M2 & Final |

* **M1 (Sun 29 Nov):** Proposal finalized, repository published, components assigned.
* **M2 (Sun 6 Dec):** Core data structures (`Sorting`, `MinHeap`, `BST`, `HashTable`, `UnionFind`, `Stack/Queue`) completed and tested.
* **M3 (Sun 13 Dec):** Graph representations, `Fault Isolation`, `MST`, and `Dijkstra's Shortest Path` operational.
* **Code Freeze (Sat 19 Dec):** Empirical benchmarks, final documentation, and presentation slides completed.

---

## 9. Project Structure

```text
Power-Grid-Designer/
├── .streamlit/         # Streamlit app configuration
├── data/               # substations.csv & cables.csv
├── data_structures/    # __init__.py, graph.py, hash_table.py, bst.py, heap.py, queue_stack.py, union_find.py
├── algorithms/         # __init__.py, mst.py, shortest_path.py, fault_isolation.py, sorting.py
├── plots/              # benchmark plots (doubling-ratio results)
├── screenshots/        # demo images used in this README
├── presentation/       # Final project presentation
├── benchmarks.py       # Doubling-Ratio empirical timing tests
├── main.py             # Streamlit app entry point
└── requirements.txt    # Python dependencies
```

## Final Presentation
The final project presentation is available [here](presentation/Power_Grid_Designer.pptx).