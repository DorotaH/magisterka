from sys import stdin, stdout

t = int(stdin.readline())
for i in range(t):
    n, m = list(map(int, stdin.readline().split()))
    arr = list(map(int, stdin.readline().split()))
    if not sum(arr) == m:
        print("NO")
    else:
        print("YES")
