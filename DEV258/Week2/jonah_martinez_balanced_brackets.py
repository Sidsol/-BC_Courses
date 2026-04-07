#Assignment: balance_bracket.py Generalized Balanced Brackets check
#Class: DEV 258
#Date: 10/13/2025
#Author: Jonah Martinez
#Description: Program to check if an expression has balanced brackets using a Stack.

from stack import Stack

def balanced_brackets(expr):
    ''' Function to check if expr has balanced parentheses'''
    bracket_stack = Stack()
    
    # for loop to iterate through the expression
    for char in expr:
        # checks if it is an opening bracket
        if char == '(':
            bracket_stack.push(char)
        # checks if it is a closing bracket
        elif char == ')':
            try:
                bracket_stack.pop()
            except:
                return False
            
    if bracket_stack.size() == 0:
        return True
    
    return False

openers = '([{'
closers = ')]}'
def balanced_brackets_general(expr):
    ''' Function to check if expr has balanced brackets of these types:
     '( )', '[ ]', '{ }'
 '''
    bracket_stack = Stack()
        
    # Map closing brackets to their corresponding opening brackets
    bracket_pairs = {')': '(', ']': '[', '}': '{'}

    # For loop to iterate through the expression
    for char in expr:
        # Checks if it is an opening bracket
        if char in bracket_pairs.values():
            bracket_stack.push(char)
        # Checks if it is a closing bracket
        elif char in bracket_pairs:
            # Check if stack is empty (no matching opener)
            if bracket_stack.size() == 0:
                return False
            
            top = bracket_stack.pop()
            # Check if the closing bracket matches the opening bracket
            if bracket_pairs[char] != top:
                return False 
            
    # Stack should be empty if all brackets are balanced      
    return bracket_stack.size() == 0
    
    
def main():
    print("Welcome to the balanced brackets checker program.")    
    ans = 'y'
    while ans == 'y':
        expression = input("Enter the expression to be checked for balanced brackets: ")
        # isBalanced = balanced_brackets(expression)
##uncomment below line when ready with the generalized version
        isBalanced = balanced_brackets_general(expression)
        if isBalanced:
            print("Brackets are balanced.")
        else:
            print("Brackets are NOT balanced.")
        ans = input("Continue?(y/n): ").lower()

    print("Goodbye")

if __name__ == "__main__":
    main()

        
