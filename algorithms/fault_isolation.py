from data_structures.graph import Graph
from data_structures.queue_stack import Stack, Queue


def is_edge_disabled(edge, disabled_edge):

    if not disabled_edge:
        return False
    else:
        u_disabled, v_disabled = disabled_edge
        return (edge.u == u_disabled and edge.v == v_disabled) or (edge.u == v_disabled and edge.v == u_disabled)
    



def dfs_connected_components(graph, disabled_edge=None):
    
    marked = [False] * graph.V
    components = []

    for s in range(graph.V):
        if not marked[s]:
            connected_comp = []
            stack = Stack()
            stack.push(s)
            marked[s] = True

            while not stack.isEmpty():
                v = stack.pop()
                connected_comp.append(v)

                for edge in graph.get_neighbors(v):
                    if is_edge_disabled(edge, disabled_edge):
                        continue
                    w = edge.other_side(v)
                    if not marked[w]:
                        marked[w] = True
                        stack.push(w)

            components.append(connected_comp)

    return components


def bfs(graph, start_node, target_node, disabled_edge=None):
    
    marked = [False] * graph.V
    edge_to = [-1] * graph.V
    dist_to = [-1] * graph.V

    queue = Queue()
    queue.enqueue(start_node)
    marked[start_node] = True
    dist_to[start_node] = 0

    while not queue.isEmpty():
        v = queue.dequeue()
        if v == target_node:
            break

        for edge in graph.get_neighbors(v):
            if is_edge_disabled(edge, disabled_edge):
                continue
            w = edge.other_side(v)
            if not marked[w]:
                queue.enqueue(w)
                marked[w] = True
                edge_to[w] = v
                dist_to[w] = dist_to[v] + 1

    if not marked[target_node]:
        return [], -1

   
    path_stack = Stack()
    curr = target_node
    while curr != start_node:
        path_stack.push(curr)
        curr = edge_to[curr]
    path_stack.push(start_node)

    path = []
    while not path_stack.isEmpty():
        path.append(path_stack.pop())

    return path, dist_to[target_node]


def simulate_fault(graph, generation_nodes, failed_u, failed_v):
    
    disabled_edge = (failed_u, failed_v)
    components = dfs_connected_components(graph, disabled_edge=disabled_edge)

    powered_nodes = []
    isolated_nodes = []

    for comp in components:
        has_power=False
        for node in comp:
            if node in generation_nodes:
                has_power=True
                break
        if has_power:
            powered_nodes.extend(comp)
        else:
            isolated_nodes.extend(comp)

    return {
        "failed_cable": disabled_edge,
        "total_components": len(components),
        "components": components,
        "powered_substations": powered_nodes,
        "isolated_substations": isolated_nodes,
    }


if __name__ == "__main__":
    g = Graph(5)
    g.add_edge(0, 1, 100, 1.2, directed=True)   
    g.add_edge(1, 2, 150, 0.8, directed=False)
    g.add_edge(2, 3, 120, 0.5, directed=False)
    g.add_edge(1, 4, 200, 1.5, directed=False)

    print("1. Components before fault:", dfs_connected_components(g))
    print("2. Shortest hops (0 -> 3):", bfs(g, 0, 3))

    report = simulate_fault(g, generation_nodes=[0], failed_u=1, failed_v=2)
    print("3. Fault Report (cut 1-2):", report)
    print("4. Shortest hops (0 to 3) after fault:", bfs (g, 0, 3, disabled_edge=(1, 2)))