n, k = list(map(int, input().split()))
a = list(map(int, input().split()))
m = 0
for i in a:
    if 0 == k % i:
        m = max(m, i)
print(k // m)
