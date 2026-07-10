t = int(input())
for _ in range(t):
    n = int(input())

    thv = []
    for i in range(n):
        small = i + 1
        big1 = n + 2 * i + 1
        big2 = n + 2 * i + 2
        thv.extend([small, big1, big2])

    print(' '.join(map(str, thv)))