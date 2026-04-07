class LinkedList:
    def __init__(self):
        self.head = None
    
    def isEmpty(self):
        return True if self.head == None else False
    
    def add(self, data):
        node = Node(data)
        if self.isEmpty():
           self.head = node 
        else:
            curr = self.head
            while (curr.next):
                curr = curr.next
        
            #curr is pointing to the last node
            # update the next pointer
            curr.next == node
    def size():
        pass
    
    def remove(self, data):
        pass
    
    def search(self, data):
        pass
    
    def index(self, data):
        pass
    
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        
        