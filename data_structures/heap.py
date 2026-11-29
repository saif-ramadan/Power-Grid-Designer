'''
MinHeap

+ the insert function used to add value to heap
+ the swim function used to restore the heap order after inserting new element by moving it up
+ the is_empty function used to check if heap is empty
+ the del_min function used to return the minimum value and remove it from the heap 
+ the sink function used to restore the heap order after deleting an element by moving it down
+ the peek_min function used to return the minimum value without removing it from the heap
+ the size function used to return the number of elements in the heap

'''




class Min_Heap:
    def __init__(self):
        self.li =[]

    def insert(self,value):
        self.li.append(value)
        i=len(self.li)-1
        self.swim(i)

    def swim(self,k):
        while k>0 and self.li[k]<self.li[(k-1)//2] :
            x=self.li[k]
            self.li[k]=self.li[(k-1)//2]
            self.li[(k-1)//2]=x
            k=(k-1)//2

    def is_empty(self):
        if len(self.li)==0:
            return True
        else:
            return False

    def del_min(self):
        if self.is_empty() is True:
            return None
        else:
            x=self.li[0]
            i=(len(self.li)-1)
            self.li[0]=self.li[i]
            self.li[i]=x
            min_element=self.li.pop()
            if(self.is_empty() is False):    
                self.sink()
                return min_element
            else:
                return min_element


    def sink(self):
        i=0
        while True:
            left_ch=2*i+1
            right_ch=2*i+2
            mini=i

            if(left_ch<len(self.li)) and (self.li[left_ch]<self.li[mini]):
                mini=left_ch
            if(right_ch<len(self.li)) and (self.li[right_ch]<self.li[mini]):
                mini=right_ch
            if(mini != i):
                x=self.li[mini]
                self.li[mini]=self.li[i]
                self.li[i]=x
                i=mini
            else:
                break

    def peek_min(self):
        if self.is_empty() is True:
            return None
        else:
            min_element=self.li[0]
            return min_element

    def size(self):
        return len(self.li)



if __name__ == "__main__":
    c=Min_Heap()
    val=[8,3,2,3,2]
    for n in val:
        c.insert(n)
    print(c.li)
    print(c.size())
    print(c.peek_min())
    print(c.li)
    for i in val:
        print(c.del_min())
    print(c.del_min())
    print(c.li)
    
