#Assignment: listcomp.py List operations comparison
#Class: DEV 258
#Date: 09/29/2025
#Author: Jonah Martinez
#Description: Compare time efficiency of list operations. 

from time import time

# 1.List Concatenation: list1 = list1 + [k]
def listConcatenation(n):
    list1 = []
    for k in range(n):
        list1 = list1 + [k]
    return list1

# 2.Compound Assignment operator: list1 += [k]
def listCompoundAssignment(n):
    list1 = []
    for k in range(n):
        list1 += [k]
    return list1

# 3.Append method: list1.append(k)
def listAppend(n):
    list1 = []
    for k in range(n):
        list1.append(k)
    return list1

# 4.List comprehension: [k for k in range(n)]
def listComprehension(n):
    return [k for k in range(n)]

# 5.List constructor list(range(n))
def listConstructor(n):
    return list(range(n))

def main():
    n = 1000
    print("calling listConcatenation(1000) function 2000 times")
    now = time()
    for _ in range(2000):
        listConcatenation(n)
    elapsed1 = time() - now

    print("calling listCompoundAssignment(1000) function 2000 times")
    now = time()
    for _ in range(2000):
        listCompoundAssignment(n)
    elapsed2 = time() - now

    print("calling listAppend(1000) function 2000 times")
    now = time()
    for _ in range(2000):
        listAppend(n)
    elapsed3 = time() - now

    print("calling listComprehension(1000) function 2000 times")
    now = time()
    for _ in range(2000):
        listComprehension(n)
    elapsed4 = time() - now

    print("calling listConstructor(1000) function 2000 times")
    now = time()
    for _ in range(2000):
        listConstructor(n)
    elapsed5 = time() - now
    
    print(f"listConcatenation\t{elapsed1:.4f}")
    print(f"listCompoundAssignment\t{elapsed2:.4f}")
    print(f"listAppend\t\t{elapsed3:.4f}")
    print(f"listComprehension\t{elapsed4:.4f}")
    print(f"listConstructor\t\t{elapsed5:.4f}")

if __name__ == "__main__":
    main()