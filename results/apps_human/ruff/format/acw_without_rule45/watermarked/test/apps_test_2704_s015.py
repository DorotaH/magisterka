n, q = list(map(int, input().split()))
l = list(map(int, input().split()))
a = max(l)
b = min(l)
for _ in range(q):
    y = int(input())
    if y >= b and a >= y:
        print("Yes")
    else:
        print("No")
