n, m = [int(x) for x in input().split()]
k = [int(x) for x in input().split()]
a = min(k)
b = max(k)
for i in range(m):
    c = int(input())
    if not (c >= a and c <= b):
        print("No")
    else:
        print("Yes")
