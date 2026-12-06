class Edge:
    def __init__(self, u, v, install_cost, power_loss, directed=False):
        self.u = u
        self.v = v
        self.install_cost = float(install_cost)
        self.power_loss = float(power_loss)
        self.directed = directed

    def other_side(self, vertex):
        if vertex == self.u:
            return self.v
        else:
            return self.u

    def __repr__(self):
        if self.directed :
            arrow = "->"
        else:
            arrow = "--"    
        return f"({self.u} {arrow} {self.v})"

class Graph:
    def __init__(self, num_vertices):
        self.V = num_vertices
        self.E = 0
        self.adj = []
        self.all_edges = []

        for i in range(num_vertices):
            self.adj.append([])

    def add_edge(self, u, v, install_cost, power_loss, directed=False):
        edge = Edge(u, v, install_cost, power_loss, directed)

        if directed == True:
            self.adj[u].append(edge)
        else:
            self.adj[u].append(edge)
            self.adj[v].append(edge)

        self.all_edges.append(edge)
        self.E += 1

    def get_neighbors(self, v):
        return self.adj[v]

if __name__ == "__main__":
    g = Graph(3)
    g.add_edge(0, 1, 500, 2.5, False)
    g.add_edge(1, 2, 800, 1.2, True)

    print(g.V)
    print(g.E)
    print(g.get_neighbors(0))
    print(g.get_neighbors(1))
    print(g.get_neighbors(2))