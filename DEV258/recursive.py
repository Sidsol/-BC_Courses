# def listsum(numList) :
#     if len (numList) == 1:
#         return numList[0]
#     else:
#         return numList[0] + listsum (numList [1:])

# print(listsum([1,-1,4,7,9]) )


# Room 2: Find max of digits of a number

def largestNum(number):
    # base case
    if number < 10:
        return number
    
    # recursion call
    last_digit = number % 10
    remaining = number // 10
    
    return max(last_digit, largestNum(largestNum(remaining)))

number = 0

print(largestNum(number))