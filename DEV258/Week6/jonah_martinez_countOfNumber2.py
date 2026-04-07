# Assignment: Recursion Assignment
# Class: DEV 258
# Date: 11/10/2025
# Author: Jonah Martinez
# Description: Function to find count of how many times a given number appears in an unsorted list.

import random

#Public function that uses binary search algorithm to find the index
# of the one of the occurances of the given value if it is found, otherwise return -1
# Should not create slices of the list. should use Public/private pair of functions.
def binarySearchRecursive(mylist, value):
    '''Public function that initiates binary search on the entire list'''
    return _binarySearchRecursiveHelper(mylist, value, 0, len(mylist) - 1)


def _binarySearchRecursiveHelper(mylist, value, low, high):
    '''Private helper function that performs recursive binary search
    Returns the index of value if found, otherwise returns -1
    '''
    # Base case: if low exceeds high, value not found
    if low > high:
        return -1
    
    # Calculate middle index
    mid = (low + high) // 2
    
    # Check if value is at mid
    if mylist[mid] == value:
        return mid
    # If value is smaller, search left half
    elif value < mylist[mid]:
        return _binarySearchRecursiveHelper(mylist, value, low, mid - 1)
    # If value is larger, search right half
    else:
        return _binarySearchRecursiveHelper(mylist, value, mid + 1, high)



def countOfNumber(mylist, number):
    ''' Function to find count of duplicates of given item in the given unsorted list.
    '''
    # First create a sorted version of mylist
    sorted_list = sorted(mylist)
    
    # call binarySearchRecursive function with the sorted list and number to
    # get the index of the number.
    index = binarySearchRecursive(sorted_list, number)
    
    # If number was not found, return 0
    if index == -1:
        return 0
    
    # Starting at that index, count number of occurrences if the number
    count = 1
    
    # Count occurrences to the left of found index
    left = index - 1
    while left >= 0 and sorted_list[left] == number:
        count += 1
        left -= 1
    
    # Count occurrences to the right of found index
    right = index + 1
    while right < len(sorted_list) and sorted_list[right] == number:
        count += 1
        right += 1
        
    
    return count   
        
def main():
    list1 = [40, 1, 2, 86, 4, 100, 9, 100, 35, 10, 21, 82, 26, 59, 72, 100, 98,
             25, 1, 61, 84, 75, 88, 52, 3, 81, 69, 75, 51, 88, 13, 8, 27, 47, 55,
             16, 15, 57, 85, 75, 99, 23, 59, 90, 69, 53, 32, 54, 42, 65, 87, 63,
             96, 24, 87, 100, 3, 75, 21, 8, 81, 37, 16, 5, 22, 29, 12, 45, 48, 4,
             4, 25, 25, 7, 7, 24, 67, 7, 34, 97, 21, 55, 39, 64, 23, 41, 49, 34, 57, 53,
             13, 35, 86, 23, 3, 51, 3, 78, 5, 46, 89, 91, 73, 35, 48, 99, 85, 80, 11,
             55, 7, 89, 97, 49, 17, 43, 90, 66, 43, 21, 60, 30, 86, 93, 42, 55, 22, 89,
             75, 8, 84, 43, 35, 53, 4, 100, 17, 32, 71, 37, 88, 15, 1, 57, 100, 84,
             40, 17, 57, 6, 35, 97, 74, 29, 5, 66, 42, 43, 34, 26, 94, 75, 72, 22,
             60, 36, 50, 68, 99, 37, 61, 67, 27, 72, 34, 57, 1, 32, 31, 93, 59, 56,
             71, 95, 40, 69, 43, 2, 83, 93, 52, 38, 81, 80, 50, 41, 75, 95, 5, 8, 65, 67]

    print("Welcome to Count of Number Program")

    print("Searching from the unsorted list...")
    print(list1)
    searchNumbers = [1,21,92,100]
    for number in searchNumbers:
        print("Searching ", number)
        print(f"Number {number} appears {countOfNumber(list1,number)} times in the list")

    print("Searching a random number")
    number = random.randint(1,100)
    print(f"Number {number} appears {countOfNumber(list1,number)} times in the list")
    
    
if __name__ == "__main__":
    main()
    
