# cook your dish here
n, k = [int(x) for x in input().split()]
a = [int(x) for x in input().split()]
l = min(a)
h = max(a)
for _ in range(k):
    q = int(input())
    if l <= q and h >= q:
        print("Yes")
    else:
        print("No")
