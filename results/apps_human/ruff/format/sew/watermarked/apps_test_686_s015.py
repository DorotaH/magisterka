from sys import stdin, stdout

n = int(stdin.readline().strip())
for i in range(n):
    n, m = list(map(int, stdin.readline().strip().split()))
    if not (n - m == 1):
        print("YES")
    else:
        print("NO")
