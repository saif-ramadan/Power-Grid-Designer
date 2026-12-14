'''
dijkstra function

+ returns the total power_loss and shortest path to target point 
  from a start point
+ returns None if the target point or the start point doesn't 
  exist or if there is no path between them
+ shortest path depends on power_loss
+ power_loss values are non negative 

'''


from data_structures.heap import Min_Heap
from data_structures.graph import Graph
import math

def dijkstra(graph,start,target):
    if start <0 or start >= graph.V:
        return None
    if target <0 or target >= graph.V:
            return None
    distances=[math.inf]*graph.V
    distances[start]=0
    parent=graph.V*[-1]
    priority_q=Min_Heap()
    priority_q.insert((0,start))
    shortest_path=[]


    while not priority_q.is_empty() :
        distance,ver=priority_q.del_min()
        if distance!=distances[ver]:
            continue
        
        for i in graph.get_neighbors(ver):
            if i.directed == True:
                next_ver=i.v
            else:
                next_ver=i.other_side(ver)

            new_distance=distance+i.power_loss

            if new_distance<distances[next_ver]:
                distances[next_ver]=new_distance
                priority_q.insert((new_distance,next_ver))
                parent[next_ver]=ver
            
    if distances[target]==math.inf:
        return None

    i=target
    while(i !=start):
        shortest_path.append(i)
        i=parent[i]
    shortest_path.append(start)
    shortest_path.reverse()
    return distances[target],shortest_path

                
if __name__ == '__main__':
   g=Graph(5)
   g.add_edge(0,1,1,4)
   g.add_edge(0,2,1,2)
   g.add_edge(2,1,1,1)
   g.add_edge(1,3,1,3)
   g.add_edge(2,3,1,8)
   print(dijkstra(g,0,3))


   g=Graph(3)
   g.add_edge(0,1,1,5,directed=True)
   print(dijkstra(g,1,0))
   print(dijkstra(g,-1,0))
   print(dijkstra(g,0,1))


   g=Graph(5)
   g.add_edge(0,1,1,4)
   g.add_edge(0,2,1,2)
   g.add_edge(2,1,1,1)
   g.add_edge(3,4,1,3)
   print(dijkstra(g,1,3))

