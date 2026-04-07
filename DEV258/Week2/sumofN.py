#Program to compare complexity of two algorithms to calculate
# sum of first n integers
import time
def sumOfN(n):
    total = 0
    for i in range(1,n+1):
        total += i

    return total

def sumOfN2(n):
    total = n*(n+1) / 2
    return total

def calculateAverageTimeSumOfN(n):
    start = time.time()
    for i in range(10):
        s = sumOfN(n)
    end = time.time()
    end = (end - start)/10
    print(f"Calculated sum of {n} to be {s} in {end} sec")


def calculateAverageTimeSumOfN2(n):
    start = time.time()
    total = 0
    for i in range(100000):
        s = sumOfN2(n)
    end = time.time()
    end = (end - start)/100000
    print(f"Calculated sum of {n} to be {s} in {end} sec")
def main():
    print("Calling calculateAverageTimeSumOfN")
    for i in [10000,100000, 1000000]:
        calculateAverageTimeSumOfN(i)

    print("Calling calculateAverageTimeSumOfN2")
    for i in [10000,100000, 1000000]:
        calculateAverageTimeSumOfN2(i)

if __name__ == "__main__":
    main()

    
    
