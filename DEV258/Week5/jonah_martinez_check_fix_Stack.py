# Assignment: Midterm fix stack
# Class: DEV 258
# Date: 10/30/2025
# Author: Jonah Martinez


from stack import Stack
def fix_Stack(s:Stack): #ADD YOUR IMPLEMENTATION
#Function that takes a stack as argument and fixes it so that the
#   stack's elements are in non-decreasing order from top to bottom,
#   by removing from the stack any element that is smaller than any element(s)
#   on top of it.
#   E.g. original:
#   bottom [6, 23, 17, 17, 10, 4, 8, 13, 2, 10, 7, 1] top
#   after fix_Stack
#   bottom [23, 17, 17, 13, 10, 7, 1] top
#   NOTE: You can only use a temporary Stack or a temporary Queue (and no other structure such as
#   a list) in your processing to save the elements as you pop them
#   from the original stack to compare them.

    # Edge case: empty or single element stack
    if s.isEmpty() or s.size() == 1:
        return
    
    # Store the elements of s in a temporary storage
    temp = Stack()
    
    # Add the first element as first max value
    temp.push(s.pop())
    
    # Go through the first stack till empty
    while not s.isEmpty():
        current = s.pop()
        
        # if current value is greater than the value of the top stack keep it.
        if current >= temp.peek():
            temp.push(current)
        
        # any other value should be removed
            
    # rebuild the original stack
    while not temp.isEmpty():
        s.push(temp.pop())
        
def create_Stack(l):
    '''Method to create a stack with elements from the list
    '''
    s = Stack()
    for k in l:
        s.push(k)
    return s

def check_Contents(l,s):
    '''confirm contents are the same in the list and the stack
    Note: the stack will be left empty at the end of the function.
    '''
    if (len(l) != s.size()):
        return False
    k = len(l)-1
    while (not s.isEmpty()):
        if (l[k] != s.pop()):
            return False
        k -= 1
    return (k == -1)

def main():
    lol = [
           [[], []],
           [[10], [10]],
           [[20,5,10,4], [20,10,4]],
           [[20,11,6,0],[20,11,6,0]],
           [[6, 23, 17, 17, 10, 4, 8, 13, 2, 10, 7, 1],
               [23, 17, 17, 13, 10, 7, 1]],
           [[10,20,30,40,50], [50]],
           ]           
    # Create a list of stacks from the above data
    all_Stacks = [create_Stack(lol[k][0]) for k in range(len(lol))]
    
    print("Checking result of calling fix_Stack")
    for k in range(len(all_Stacks)):
        print(f"Calling fix_Stack on {all_Stacks[k]}:")
        print(f"\texpecting {lol[k][1]}")
        fix_Stack(all_Stacks[k])
        print(f"\t Contents: {all_Stacks[k]}")
        ### Uncomment the following line to check the contents after fix_Stack is called 
        assert(check_Contents(lol[k][1], all_Stacks[k]))
    print("Goodbye!")
        
if __name__ == "__main__":
    main()



    

    
