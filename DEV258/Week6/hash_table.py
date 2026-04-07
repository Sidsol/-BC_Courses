class HashTable:

    def __init__ (self, tablesize):
        self.size = tablesize
        self. slots = [None] * self.size # List to hold keys
        self. data = [None] * self.size # List to hold value
        self.count = 0
        
    def __hashFunction(self, key, size):
        return key % size # remainder operation gives the hashvalue
    
    def put(self, key, value):
        
        # calculate the hashvalue
        hashvalue = self.__hashFunction(key, self.size) # index
        
        if (self.slots[hashvalue] == None): #slot is empty, new key/value
            self.slot[hashvalue] = key
            self.data[hashvalue] = value
        else:
            if (self.slots[hashvalue] == key): #key was found, update the value
                self.data[hashvalue] = value
            else:
                #collision
                raise IndexError("Collision detected.")
            
    def get(self, key):
        # calculate the hashvalue
        hashvalue = self.__hashFunction(key, self.size) # index
        
        if (self.slots[hashvalue] == None): #slot is empty
            # key was not
            return None
        else:
            if (self.slots[hashvalue] == key): #key was found, update the value
                self.data[hashvalue] = value
            else:
                #collision
                raise IndexError("Collision detected.")