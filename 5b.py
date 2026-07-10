n, k = map(int, input().split())

MOD = 10 ** 9 + 7

dp = [0] * (n + 1)
dp[0] = 1

thv = 0

for i in range(1, n + 1):
    thv = (thv + dp[i-1]) % MOD

    if i - k - 1 >= 0:
        thv = (thv - dp[i-k-1] + MOD) % MOD
    dp[i] = thv

print(dp[n])
