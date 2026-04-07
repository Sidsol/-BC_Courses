#Helper method to swap two items at index values i & j in a list
def swap(l, i, j ) :
    l[i], l[j] = l[j], l[i]

def bubbleSort (mylist) :
    size = len (mylist)
    for passnum in range (size - 1) :# 0, 1, .. size- 2
        for index in range (size - 1 - passnum) : #0, 1, size - 1 - passnum-1
            if (mylist[index] > mylist[index+1]) :
                #swap the items
                swap (mylist, index, index+1)
            else:
                pass
        #end of pass
        print (passnum, mylist)
        #list is sorted

def selectionSort (mylist) :
    size = len (mylist)
    for slot in range (size - 1,0,-1) :#slot where the next largest item will be p
        indexOfLargest = 0
        for index in range (1, slot+1):
            if (mylist[index] > mylist[indexOfLargest]):
                indexOfLargest = index
            else:
                pass
        swap(mylist, indexOfLargest, slot)
        print(slot, mylist)
        
        
def insertionSort(mylist):
    size = len(mylist)
    for passnum in range(1, size):
        current = mylist[passnum]
        index = passnum
        while (index > 0 and current < mylist[index - 1]):
            swap(mylist, index, index-1)
            index -= 1
        print(passnum, mylist)
        
mylist=[54, 26, 93, 17, 59, 5, 85]
insertionSort(mylist)
## bubble sort is good for small number of changes and allows for short circuit
# selection is good for very random input as it does less comparisons 