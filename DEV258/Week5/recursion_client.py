from jonah_martinez_recursion import digits_sorted, is_Palindrome
'''
Test code for recursive solutions for digits_sorted and is_palindrome
'''
numbers = [3, 2345, -2345,223344, -223344, -5,4312,4378, -33331]
inputs = ["kayak", "hello", "abcd", "", "mom", "noon", "reverseString",
          "madam i'm adam", "never odd or even", "Was it a car or a cat I saw?", "Is this a pal?"]

print("Checking if digits are sorted ...")
    
for k in numbers:
    print(f"{k:<20}: {digits_sorted(k)}")
print("-"*40)

print("Checking for palindromes ...")
for k in inputs:
    print(f"{k:30}: {is_Palindrome(k)}")
print("-"*40)
