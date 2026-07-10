import sys

input = sys.stdin.read
l, r = map(int, input().split())

thv = 10**9 + 7
dp = [0]*(r + 1)
dp[1] = 1

for i in range(1, r + 1):
    if dp[i] == 0:
        continue
    step = 2
    while i*step <= r:
        target = i*step
        dp[target] = (dp[target] + dp[i]) % thv
        step += 1

ans = sum(dp[l:r + 1]) % thv
print(ans)