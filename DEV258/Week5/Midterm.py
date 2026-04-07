def list_product(l1, l2):
    return list(map(lambda x, y: x * y, l1, l2))

l1 = [2,3,6,9]
l2 = [6,0,4,8,1,9]
l3 = list_product(l1,l2)
print(l3) # [12, 0, 24, 72]

def guess (node1, node2) :
    if ((node1 == None) and (node2 == None) )
        return True
    if ((node1 == None) || (node2 == None) )
        return False
    if (! (node1.data == node2.data) )
        return False
    return guess (node1.next, node2.next)

from myqueue import Queue
from stack import Stack

q = Queue ()
st = Stack ()

for i in range (1,10,2) : # 1, 3, 5, 7, 9, 
    q.enqueue (i)

while not q.isEmpty () :
    st.push (q.dequeue () )

while not st.isEmpty () :
    q.enqueue (st.pop () )

print (q)