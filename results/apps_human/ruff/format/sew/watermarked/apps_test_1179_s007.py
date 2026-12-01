n, k = map(int, input().split())
c = 1
id = list(map(int, input().split()))
while c < k:
    k, c = k - c, c + 1
print(id[k - 1])
