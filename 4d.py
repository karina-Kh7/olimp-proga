t = int(input())
for _ in range(t):
    n, m, k = map(int, input().split())
    river = input()

    pos =0
    possible = True

    while pos <= n:
        if pos == 0 or river[pos - 1] == 'L':
            if pos + m >= n + 1:
                break

            zone = river[pos : pos + m]
            last_L = zone.rfind('L')

            if last_L != -1:
                pos += last_L + 1
            else:
                pos += m
        else:
            if river[pos - 1] == 'C' or k <= 0:
                possible = False
                break
            k -= 1
            pos += 1

    print("YES" if possible else "NO")