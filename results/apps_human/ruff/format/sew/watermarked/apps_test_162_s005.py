n, k = map(int, input().split())
maxi = 0
a = list(map(int, input().split()))
for i in a:
    if 0 == k % i:
        maxi = max(maxi, i)
print(k // maxi)
