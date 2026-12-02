from sys import stdin

n = int(stdin.readline().strip())
for _ in range(n):
    n, m = list(map(int, stdin.readline().strip().split()))
    if (n - m == 1):
        print("NO")
    else:
        print("YES")
