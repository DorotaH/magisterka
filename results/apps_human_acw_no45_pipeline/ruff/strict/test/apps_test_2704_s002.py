n, m = [int(x) for x in input().split()]
t = [int(x) for x in input().split()]
p = min(t)
q = max(t)
for _ in range(m):
    r = int(input())
    if r >= p and q >= r:
        print("Yes")
    else:
        print("No")
