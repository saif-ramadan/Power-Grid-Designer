'''
Union_Find

+ the find function searches for the root of an item 
+ the union function merge the two groups of two items by rank
+ the connected function check if the two items belong to the same group

'''

class UnionFind:
    def __init__(self,n):
        self.parent=[]
        for i in range(n):
            self.parent.append(i)
        self.rank=[0]*n

        
    def find(self, item):
        if item !=self.parent[item]:
           self.parent[item]=self.find(self.parent[item])
        return self.parent[item]


    def union(self, item1,item2):
        root_item1=self.find(item1)
        root_item2=self.find(item2)
        if root_item1 != root_item2:
            if self.rank[root_item1] > self.rank[root_item2]:
                self.parent[root_item2]= root_item1
            elif self.rank[root_item1] < self.rank[root_item2]: 
                self.parent[root_item1]= root_item2
            else:
                self.parent[root_item2]=root_item1
                self.rank[root_item1] +=1


    def connected(self,item1,item2):
        if self.find(item1) == self.find(item2):
            return True
        else:
            return False
        



if __name__ == "__main__":
    
    u=UnionFind(10)
    print(u.connected(0,1))
    print(u.connected(0,2))
    u.union(1,2)
    u.union(0,1)
    u.union(0,1)
    print(u.connected(0,1))
    print(u.connected(0,2))   #cycle_detection prove the cycle between 0,2
    print(u.connected(0,3))   #no cycle between 0,3
    u.union(1,3)
    print(u.connected(0,3))
    print(u.find(0))
    print(u.find(1))
    print(u.find(2))

    u.parent[3]=2

    # path_compression test
    print(u.parent[3])
    u.find(3)
    print(u.parent[3])

    
