n, k = list(map(int, input().strip().split()))

a = list(map(int, input().strip().split()))

maks = 0

for e in a:
    if 0 == k % e:
        maks = max(maks, e)

print(k // maks)
