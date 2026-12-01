t = int(input())
for _ in range(t):
    n, m = list(map(int, input().split()))
    a = list(map(int, input().split()))
    if not sum(a) == m:
        print("NO")
    else:
        print("YES")
