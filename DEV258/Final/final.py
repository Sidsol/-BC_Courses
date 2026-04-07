# Complexity: O(n^2)
def insertionSort(mylist):
    size = len(mylist)
    for passnum in range(size-2, -1, -1):
        current = mylist[passnum]
        index = passnum
        while (index < size-1 and current > mylist[index+1]):
            swap(mylist,index,index+1)
            index +=1
        #Uncomment to see the list after each pass    
        print(f"\t\t{mylist}") 
    return

insertionSort( [72, 20, 42, 36, 63, 56])