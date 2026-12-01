h, n = map(int, input().split())
l = list(map(int, input().split()))
a = sum(l[i] for i in range(n))
if a >= h:
    print("Yes")
else:
    print("No")
