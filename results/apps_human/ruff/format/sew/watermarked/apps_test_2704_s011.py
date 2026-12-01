n, q = list(map(int, input().split()))
a = [int(i) for i in input().split()]
p = min(a)
z = max(a)
for i in range(q):
    t = int(input())
    if not p <= t <= z:
        print("No")
    else:
        print("Yes")
