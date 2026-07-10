import sys

input = sys.stdin.read
data = input().split()

if data:
    t = int(data[0])
    pos = 1

    for _ in range(t):
        n = int(data[pos])
        c = int(data[pos + 1])
        d = int(data[pos + 2])
        pos += 3

        b = []
        for i in range(n * n):
            b.append(int(data[pos + i]))
        pos += n * n

        b.sort()

        a11 = b[0]

        generated = []
        for r in range(n):
            row_start = a11 + r * c
            for col in range(n):
                generated.append(row_start + col * d)

        generated.sort()

        if b == generated:
            print("YES")
        else:
            print("NO")