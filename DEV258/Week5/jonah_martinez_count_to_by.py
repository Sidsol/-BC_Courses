# Assignment: Midterm count to by
# Class: DEV 258
# Date: 10/30/2025
# Author: Jonah Martinez
# Recursive function named count_to_by that accepts integer parameters n and m
# and that produces output indicating how to count to n in increments of m
# separated by commas. For example, to count to 10 by 1 you'd say
# count_to_by(10, 1) producing output:
# 1, 2, 3, 4, 5, 6, 7, 8, 9, 10


def count_to_by(m,n):
    ## Add implementation here
    # Base case: Counted down to n or below
    if m <= n:
        print(m, end="")
        return
    
    # If m is greater than n, recursively call count_to_by 
    count_to_by(m - n, n)
    print(", " + str(m), end="")
    
def main():
   lists = [[10,1], [25, 4], [34, 5], [3,6], [3, 3]]

   for l in lists:
       print(f"\ncount_to_by({l[0]},{l[1]}):\t", end="")
       count_to_by(l[0],l[1])
       print()

if __name__ == "__main__":
    main()
    
