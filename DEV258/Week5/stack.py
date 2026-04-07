# Implementation of the Stack ADT using a Python List
class Stack:
    def __init__(self):
        # initialize internal list
        self.__stack = []
    def push(self, item):
        self.__stack.append(item)
    def pop(self):
        if (self.isEmpty()):#stack is empty
            raise IndexError("Stack is empty.")
        return self.__stack.pop()
    def peek(self):
        if (self.isEmpty()):#stack is empty
            raise IndexError("Stack is empty.")
        return self.__stack[-1]
    def isEmpty(self):
        return len(self.__stack) == 0
    def size(self):
        return len(self.__stack)
    def __str__(self):
        retVal = "["
        for k in range(len(self.__stack)):
            item = self.__stack[k]
            if (k > 0):
                retVal += ", " + str(item)
            else:
                retVal += str(item)
        return retVal + "]"

