# Assignment: Recursion Assignment
# Class: DEV 258
# Date: 10/30/2025
# Author: Jonah Martinez
# Description: Created two function and their related private-public function pair.
# First function checks if a the digits in a number are sorted in non-decreasing order.
# Second function checks if a string is a palindrome. 

def  digits_sorted(n):
    # handle negative case
    return(_digits_sorted(abs(n)))

def _digits_sorted(n):
    # Base case single digit
    if n < 10:
        return True

    # Recursive case
    last = n % 10 # extract the last digit
    removed_last = n // 10 # remove the last digit
    second_to_last = removed_last % 10 # extract the second to last digit
    
    # If second to last digit is greater than the last digit we can return false and ignore stop recursion
    # otherwise we continue to recursively call the _digits_sorted function till we reach base case.
    return second_to_last <= last and _digits_sorted(removed_last)


def is_Palindrome(str:str):
    return _is_Palindrome_helper(str, 0, len(str) - 1)
        
def _is_Palindrome_helper(str:str, left:int, right:int):
    # Skip non-alpha characters from left
    while left < right and not str[left].isalpha():
        left += 1
    
    # Skip non-alpha characters from right
    while left < right and not str[right].isalpha():
        right -= 1
    
    # Base case pointers have met or crossed
    if left >= right:
        return True
    
    # Compare characters
    if str[left].lower() != str[right].lower():
        return False
    
    # Recurse case with next positions
    return _is_Palindrome_helper(str, left + 1, right - 1)

