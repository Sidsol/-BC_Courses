# Assignment: Midterm Switch Pairs problem 
# Class: DEV 258
# Date: 10/30/2025
# Author: Jonah Martinez

#Simple definition of a LinkedList class and client code to test switchPairs method
#Define Node class representing an item in a Linked List
class Node:
        def __init__(self, data):
            self.data = data
            self.next = None
        def __str__(self):
            return str(self.data)

class LinkedList:
    def __init__(self):
        self.head = None

    def isEmpty(self):
        return (self.head == None)

    def add(self,data):
        '''Method to add the data to the end of list '''
        node = Node(data)
        if (self.isEmpty()):
             #add the first node to this empty list
            self.head = node
        else:
            curr = self.head
            while (curr.next):
                curr = curr.next
            #Reached the end of the linked list
            curr.next = node # add the new node at the end
    def size(self):
        if (self.isEmpty()):             
            return 0
        else:
            count = 0
            curr = self.head
            while (curr):
                count += 1
                curr = curr.next
            #Reached the end of the linked list
            return count
    def __str__(self):
        '''Function to get a string representation of the list'''
        retVal = "["
        curr = self.head
        while curr:
            retVal += str(curr) + (", " if curr.next else "")
            curr = curr.next

        retVal += "]"
        return retVal

    ''' method switches the order of values in the list in a pairwise fashion. 
    It should switch the order of the first two values, then switch the order of the next two, switch the order of the next two, 
    and so on. If the list contains an odd number of values, the final element is not moved. 
    '''
    def switchPairs(self:Node): #Implement this method
        # Edge case: retun if LinkedList is empty or only has one element will not attempt to swap
        if self.isEmpty() or self.head.next == None:
            return

        prev_pair = None
        curr = self.head
        
        # Check that two pairs exist, if odd it will not attempt  to swap.
        while curr and curr.next:
            first = curr
            second = curr.next
            
            # Swap the pair
            first.next = second.next
            second.next = first
            
            # If this is the first pair update head
            if prev_pair == None:
                self.head = second
            else:
                prev_pair.next = second
            
            # move to the next paid, first is now pointing to the end of the first pair
            prev_pair = first
            # set curr to next value of first 
            curr = first.next
        
        return
    
def main():
     myList = LinkedList()
     myList.switchPairs()
     print(f"List: {myList}")


     numbers = [10,25,31,47,52,81]
     print("Adding numbers ..")
     for i in range(len(numbers)):
        myList.add(numbers[i])
        print(f"Before switching: {myList}")
        myList.switchPairs()
        print(f"After switching: {myList}")




if __name__ == "__main__":
     main()
