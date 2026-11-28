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

    # check if list is empty
    def is_empty(self):
        if len(self.li)==0:
            return True
        else:
            return False

    # return the minimum value and remove it from the  list 
    def del_min(self):
        if self.is_empty() is True:
            return None
        else:
            x=self.li[0]
            i=(len(self.li)-1)
            self.li[0]=self.li[i]
            self.li[i]=x
            min_el=self.li.pop()
            if(self.is_empty() is False):    
                self.sink()
                return min_el
            else:
                return min_el
                
    # restore the heap order of list after deleting an element by moving it down
    def sink(self):
        i=0
        while True:
            l_ch=2*i+1
            r_ch=2*i+2
            min=i

            if(l_ch<len(self.li)) and (self.li[l_ch]<self.li[min]):
                min=l_ch
            if(r_ch<len(self.li)) and (self.li[r_ch]<self.li[min]):
                min=r_ch
            if(min != i):
                x=self.li[min]
                self.li[min]=self.li[i]
                self.li[i]=x
                i=min
            else:
                break



if __name__ == "__main__":
    c=Min_Heap()
    val=[8,3,2,3,2]
    for n in val:
        c.insert(n)
    print(c.li)
    for i in val:
        print(c.del_min())
    print(c.del_min())
    print(c.li)


    

