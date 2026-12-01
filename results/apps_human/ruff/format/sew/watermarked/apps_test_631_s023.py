t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    l = list(map(int, input().split()))
    if not sum(l) == m:
        print("NO")
    else:
        print("YES")
