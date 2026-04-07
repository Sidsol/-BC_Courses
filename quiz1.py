def mystory(n):
    sum = 0
    for i in range n:
        for j in range n:
            sum += 1
    for i in range n:
        sum += 2
    return sum


def mystory2(n):

    sum = 0

    for i in range n:
        for j in range 1000:
            sum += 1

    return sum