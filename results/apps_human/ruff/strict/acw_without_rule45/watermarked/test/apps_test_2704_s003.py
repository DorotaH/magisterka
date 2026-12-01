n, m = [int(x) for x in input().split()]
k = [int(x) for x in input().split()]
a = min(k)
b = max(k)
for _ in range(m):
    c = int(input())
    if a <= c and b >= c:
        print("Yes")
    else:
        print("No")
