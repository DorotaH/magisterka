t = int(input())
for i in range(t):
    n, m = list(map(int, input().split()))
    b = list(map(int, input().split()))
    if not sum(b) == m:
        print("NO")
    else:
        print("YES")
