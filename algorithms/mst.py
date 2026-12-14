'''
MST (Minimum Spanning Tree)

+ the prim function returns the minimum spanning tree from 
  a specific start point 
+ the kruskal function returns the minimum spanning tree 
  of a graph
+ kruskal and prim depend on install_cost as edge weight
+ kruskal and prim return (total cost , edges) or None
+ prim uses custom Min_Heap
+ kruskal uses custom UnionFind

'''


from data_structures.heap import Min_Heap
from data_structures.graph import Graph
from data_structures.union_find import UnionFind
from algorithms.sorting import merge_sort,sort_by_install_cost

def prim(graph,start):
    if start <0 or start >= graph.V:
        return None
    visited=[False]*graph.V
    mst=[]
    priority_q=Min_Heap()
    priority_q.insert((0,0,start,None))
    cost=0 
    count=0

    while not priority_q.is_empty() :
        w,counter,ver,edge=priority_q.del_min()
        if visited[ver]:
            continue
        if edge != None:
            mst.append(edge)
        cost +=w
        visited[ver]=True
        for i in graph.get_neighbors(ver) :
            if i.directed==True:
                continue
            else:
                other_ver=i.other_side(ver)
                if visited[other_ver]:
                    continue
                priority_q.insert((i.install_cost,count,other_ver,i))
                count +=1
            
    if visited!=[True]*graph.V:
        return None 
    else:
        return cost,mst



def kruskal(graph):
    mst=[]
    uf=UnionFind(graph.V)
    cost=0
    edges=graph.all_edges.copy()
    sorted_edges=merge_sort(edges,sort_by_install_cost)
    for i in sorted_edges:
        if i.directed== True:
            continue
        if uf.connected(i.v, i.u) == True:
            continue
        else:
            mst.append(i)
            cost +=i.install_cost
            uf.union(i.v,i.u)
    if len(mst)<(graph.V -1):
        return None
    else:
        return cost,mst







if __name__ == '__main__':
   g=Graph(7)
   g.add_edge(0,1,2,1)
   g.add_edge(0,2,1,1)
   g.add_edge(0,3,4,1)
   g.add_edge(1,6,10,1)
   g.add_edge(1,2,3,1)
   g.add_edge(4,5,1,1)
   g.add_edge(3,2,2,1)
   g.add_edge(3,4,5,1)
   g.add_edge(2,6,7,1)
   g.add_edge(2,4,8,1)
   g.add_edge(2,5,4,1)
   g.add_edge(5,6,6,1)
   print(prim(g,0))
   print(kruskal(g))


   g=Graph(4)
   g.add_edge(0,1,2,1)
   g.add_edge(0,2,2,1)
   g.add_edge(1,3,2,1)
   g.add_edge(2,3,2,1)
   print(prim(g,0))
   print(kruskal(g))


   g=Graph(6)
   g.add_edge(0,1,2,1)
   g.add_edge(0,2,2,1)
   g.add_edge(1,2,2,1)
   g.add_edge(3,4,2,1)
   g.add_edge(3,5,2,1)
   g.add_edge(4,5,2,1)
   print(prim(g,-1))
   print(kruskal(g))


   g=Graph(3)
   g.add_edge(0,1,2,1)
   g.add_edge(1,2,3,1,True)
   print(prim(g,0))
   print(kruskal(g))





