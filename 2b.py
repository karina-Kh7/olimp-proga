s = input().strip()
n = len(s)

for i in range(1, n + 1):
    if n % i == 0 and s == s[:i] * (n // i):
        print(i)
        break