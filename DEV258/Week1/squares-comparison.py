from time import time
def square1(n):
    return n ** 2 # squaring through the power operator
def square2(n):
    return n * n # squaring through multiplication

def main():
    timings = []

    for k in range(4):
        print("calling square1 and square2 functions 1 million times")
        now = time()
        for i in range(1000000):
            sq = square1(i)
        elapsed1 = time() - now

        now = time()
        for i in range(1000000):
            sq = square2(i)
        elapsed2 = time() - now
        timings.append((elapsed1, elapsed2))
    print(f"N\tsquare1\tsquare2")
    for k in range(len(timings)):
        print(f"{k}\t{timings[k][0]:.4f}\t{timings[k][1]:.4f}")
            
if __name__ == "__main__":
    main()
