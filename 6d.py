import sys

data = list(map(int, sys.stdin.read().split()))
if data:
    n = data[0]

    c = []
    for i in range(n):
        c.append(data[1 + i * n : 1 + (i + 1) * n])

    dp = [[0] * n for _ in range(1 << n)]

    for i in range(n):
        dp[1 << i][i] = 1

    for mask in range(1, 1 << n):
        for u in range(n):
            val = dp[mask][u]
            if val == 0:
                continue

            for v in range(n):
                if c[u][v] == 1 and not (mask & (1 << v)):
                    dp[mask | (1 << v)][v] += val

    thv = sum(dp[(1 << n) - 1])
    print(thv)