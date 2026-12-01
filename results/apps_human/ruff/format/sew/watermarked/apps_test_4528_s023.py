from sys import stdin, stdout

n = int(stdin.readline().strip())
for t in range(n):
    h, c = list(map(int, stdin.readline().strip().split()))
    ans = 0
    if 0 != c:
        ans += 60 - c
        h = h + 1
    ans += 60 * (24 - h)
    print(ans)
