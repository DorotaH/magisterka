# cook your dish here
n, q = map(int, input().split())
l = [int(x) for x in input().split()]
mn = min(l)
mx = max(l)
for _ in range(q):
    k = int(input())
    if mx >= k and mn <= k:
        print("Yes")
    else:
        print("No")
