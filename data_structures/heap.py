class Min_Heap:
    def __init__(self):
        self.li =[]

# add value to list
    def insert(self,v):
        self.li.append(v)
        i=len(self.li)-1
        self.swim(i)

# restore the heap order of list after inserting new element by moving it up
    def swim(self,k):
        while k>0 and self.li[k]<self.li[(k-1)//2] :
            x=self.li[k]
            self.li[k]=self.li[(k-1)//2]
            self.li[(k-1)//2]=x
            k=(k-1)//2

if __name__ == "__main__":
    c=Min_Heap()
    val=[5,5,3,3]
    for n in val:
        c.insert(n)
    print(c.li)
    

