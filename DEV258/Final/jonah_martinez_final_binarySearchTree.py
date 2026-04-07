# Assignment: Final binary search tree problem
# Class: DEV 258
# Date: 12/09/2025
# Author: Jonah Martinez
# Description: Implement findMaxValue and countEmpty functions for final exam

#Implementation of a BinarySearchTree class 
class Node:
    def __init__(self,data):
        self.data = data
        self.leftChild = None
        self.rightChild = None
    def __str__(self):
        return str(self.data)

class BinarySearchTree:
    def __init__(self):
        self.root = None

    def __str__(self):
        return self._strRecursive(self.root,0)

    def _strRecursive(self, node, level):
        '''Recursive function to return an ASCII version of
        90 degree rotated view of the tree
        '''
        s = ""
        if (node != None):
            s += self._strRecursive(node.rightChild, level+1)
            s += "| "*level
            s += str(node.data) + "\n"
            s += self._strRecursive(node.leftChild, level+1)
        return s

    def insert(self, data):
        
        if self.root is None:
            self.root = Node(data)
        else:
            #Call the recursive _insert function
            self._insert(data, self.root)
            
    def _insert(self, data, current):
        if data < current.data:
            if (current.leftChild != None):
                #Recurse down to the left subtree
                self._insert(data, current.leftChild)
            else:
                # Found the place to add the new node
                current.leftChild = Node(data)
                return
        elif data > current.data:
            if (current.rightChild != None):
                #Recurse down to the right subtree
                self._insert(data, current.rightChild)
            else:
                # Found the place to add the new node
                current.rightChild = Node(data)
                return
        else:
            return #found data already in the key, we don't allow duplicates in BST

    def search(self, data):
        if self.root is None:
            return False
        else:
            return self._search(data, self.root)
        
    def _search(self, data, current):
        if current is None:
            return False
        elif data == current.data: # Found the data, return True
            return True
        elif data < current.data: # data is less than current, follow left subtree
            return self._search(data, current.leftChild)
        else: # data must be greater than current, follow right subtree
            return self._search(data, current.rightChild)

    def findMaxValue(self):
        ''' *** IMPLEMENT THIS ***
        Method to find the maximum value stored in this BinarySearchTree
        Return None if the tree is empty. Follow the right subtree until you cannot go further. 
        '''
        if self.root is None:
            return None
        else:
            return self._findMaxValue(self.root)
        
    def _findMaxValue(self, current):
        if current.rightChild is None:
            return current.data
        else:
            return self._findMaxValue(current.rightChild)
        
    def countEmptyBranches(self):
        ''' *** IMPLEMENT THIS ***
        Method that returns the number of empty branches in the binary tree.
        An empty tree is considered to have one empty branch (the tree itself).
        For non-empty trees, should return the total number of empty branches among the nodes of the tree.
        A leaf node has two empty branches. A node with one non-empty child has one empty branch.
        A node with two non-empty children (a full branch) has no empty branches'''
        if self.root is None:
            return 1  # Empty tree has one empty branch
        else:
            return self._countEmptyBranches(self.root)
        
    def _countEmptyBranches(self, current):
        if current is None:
            return 1  # Found an empty branch
        else:
            # Count empty branches in both left and right subtrees
            return self._countEmptyBranches(current.leftChild) + self._countEmptyBranches(current.rightChild)

def main():
    lol = [[], [13,10,7,15,30], 
    [4,2,6,1,3,5,7], [38,74,12,3,41,99,18,62,11,55,90]]
    for k in range(len(lol)):
        print("*"*40)
        print(f"Sample Binary Search Tree Number {k+1}:")
        bst = BinarySearchTree()        
        for i in lol[k]:
            bst.insert(i)
        print(bst)
        print(f"Maximum value: {bst.findMaxValue()}, Count of Empty Braches : {bst.countEmptyBranches()}")        


if __name__ == "__main__":
    main()
