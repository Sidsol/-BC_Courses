# Assignment: LinkedList data structure
# Class: DEV 258
# Date: 10/24/2025
# Author: Jonah Martinez
# Implementation of a singly-linked list class


# Node class used in the linked list class
class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None

    def __str__(self):
        return str(self.data)


class LinkedList:
    def __init__(self):
        self.head = None

    def isEmpty(self):
        if self.head == None:
            return True
        else:
            return False

    def add(self, data):
        """Method to add data to the end of the list"""
        node = Node(data)  # Create a node to be added from the data argument

        if self.isEmpty():
            # List is empty, set the node to be the head
            self.head = node
        else:
            # Follow the linked list to the end of the list and add the node
            curr = self.head
            while curr.next:
                curr = curr.next
            assert curr.next == None  # should be at the end of the list
            curr.next = node

    def __str__(self):
        """Function to get a string representation of the list"""
        retVal = "["
        curr = self.head
        while curr and curr.next:
            retVal += str(curr) + ","
            curr = curr.next
        retVal += str(curr) if curr else ""
        retVal += "]"
        return retVal

    def size(self):
        """Return the size of the list"""
        if self.isEmpty():
            return 0
        else:
            i = 0
            curr = self.head
            while curr:
                i += 1
                curr = curr.next
            return i

    def remove(self, dataInput):
        """Method to remove the node in the list with data attribute
        equal to dataInput from the list."""
        # Follow the links till the end checking the data field at each node.
        # When the node with dataInput is identified, fix links so that the next pointer
        # of the previous node now points to the next pointer of the identified node.
        # This implies, we need to keep track of previous and current nodes, as
        # we follow the links.

        if self.isEmpty():
            # If the list is empty, error case. Raise an exception
            raise KeyError("Data not found in list")
        else:
            # At least one node present in the list
            prev = None
            curr = self.head
            found = False
            while curr and not found:
                if curr.data == dataInput:
                    found = True
                else:
                    prev = curr
                    curr = curr.next
            if not found:
                # raise an exception
                raise KeyError("Data not found in list")

            if prev == None:
                # The node with dataInput was the head node.There was no previous node
                # Adjust the head pointer
                self.head = curr.next
            else:
                # Point the next pointer of the previous node to the identified node's next pointer
                # effectively removing the current node
                prev.next = curr.next

    def search(self, data):
        if self.isEmpty():
            return False
        else:
            curr = self.head
            while curr:
                if curr.data == data:
                    return True
                curr = curr.next
            return False

    def index(self, dataInput):
        """Method returns the index or position in the list of the node with data attribute equal to dataInput.
        The index or position is zero-based. E.g. self.head is at index/position 0 and the last node has position/index
        of self.size() - 1.
        THe function should return -1 if the list is empty or if the node is not found in the list.
        """
        index = -1
        curr = self.head
        while curr:
            index += 1
            if curr.data == dataInput:
                return index
            curr = curr.next

        return -1

    def insert(self, pos, dataInput):  ##TO BE IMPLEMENTED AS HOMEWORK ##
        """Method to insert a node with dataInput as data attribute
        in the list at position 'pos' (pos is zero-based index of a node. E.g. self.head is at position 0).
        It should raise an IndexError if pos is negative or >= size of the list"""
        # Create a new node object with dataInput.
        # Next, follow the links to get to the node at index = pos. If you are at the end of the
        #      list and still not reached pos, the pos is invalid. Raise an exception.
        #      You should keep track of the previous node while following
        #      the links (similar to remove method) so that
        #      you can adjust pointers of the previous node, the current and the new nodes.
        # Make sure your code works
        #    - when the list is empty (raises IndexError)
        #    - when pos = 0 or when pos = self.size()-1
        #    - and of course in all other valid values of pos
        
        # Check if pos is negative
        if pos < 0:
            raise IndexError("Index cannot be negative")
        
        # If the list is empty, error case. Raise an exception
        if self.isEmpty():
            raise IndexError("List is empty")
        
        # Check if pos is >= size
        if pos >= self.size():
            raise IndexError("Index is out of range")
        
        # Create a new node with dataInput
        new_node = Node(dataInput)
        
        # Inserting at position 0 
        if pos == 0:
            new_node.next = self.head
            self.head = new_node
            return
        
        # Travel through nodes to node at position pos
        previous = None
        curr = self.head
        currPos = 0
        
        while curr and currPos < pos: 
            previous = curr
            curr = curr.next
            currPos += 1
        
        # Insert the new node between previous and current
        previous.next = new_node
        new_node.next = curr
        
        return

    def pop(self, pos):  ##TO BE IMPLEMENTED AS HOMEWORK ##
        """Method to remove and return the data at the node at given position 'pos' in the list.(pos is zero-based index of a node.
        E.g. self.head is at position 0). It should raise an IndexError if pos is negative or >= size of the list
        """
        # Follow the links to get to the node at index = pos. You should keep track of
        #      the previous node while following the links (similar to remove method) so that
        #      you can adjust pointers of the previous node, the current and the new nodes appropriately.
        #      You should return the data from the node at index = pos.
        # Make sure your code works
        #    - when the list is empty (raises IndexError)
        #    - when pos = 0 or when pos = self.size()-1
        #    - and of course in all other valid values of pos
        
        # Check if pos is negative
        if pos < 0:
            raise IndexError("Index cannot be negative")
        
        # If the list is empty, error case. Raise an exception
        if self.isEmpty():
            raise IndexError("List is empty")
        
        # Check if pos is >= size
        if pos >= self.size():
            raise IndexError("Index is out of range")
        
        # Pop at position 0
        if pos == 0:
            data = self.head.data
            self.head = self.head.next
            return data
        
        # Travel through nodes to node at position pos    
        prev = None
        curr = self.head
        currPos = 0
        
        while curr and currPos < pos:
            prev = curr
            curr = curr.next
            currPos += 1
            
        # Connect the previous and next node 
        prev.next = curr.next

        # Return the data at position pos        
        return curr.data

    def doubleList(self):  ##TO BE IMPLEMENTED AS HOMEWORK ##
        """Method that doubles the size of a list by appending a copy
        of the original sequence to the end of the list. E.g. if list l1 contains [1,3,5,7],
        calling l1.doubleList() will change it to [1,3,5,7,1,3,5,7]"""
        #  Follow the link to the last node and save it
        #  Follow the link again, creating new nodes with data from
        #  all the existing nodes one by one and adding them to the end
        #  making sure you stop after nodes from the original list are added.
        #  Make sure your code works when the list is empty
        
        # If the list is empty, error case. return
        if self.isEmpty():
            return
        
        # Original size
        originalSize = self.size()
        
        # Travel through nodes to find the last node     
        curr = self.head
    
        while curr.next:
            curr = curr.next
        
        # curr is now pointing to last node
        lastNode = curr
        
        # From beginning of travel to the end adding copies.
        curr = self.head
        count = 0
        
        while count < originalSize:
            # Create new node with same data
            new = Node(curr.data)
            # Add the node to the end
            lastNode.next = new
            # Move last node to the new node
            lastNode = new
            # Move current to the next node
            curr = curr.next
            count += 1

        return
