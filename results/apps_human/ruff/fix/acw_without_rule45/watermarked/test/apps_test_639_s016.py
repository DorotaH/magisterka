n, x  = map(int, input().split())
data = list(map(int, input().split()))
k = sum(bool(i not in data)
    for i in range(x))
if x in data:
    k += 1
print(k)
