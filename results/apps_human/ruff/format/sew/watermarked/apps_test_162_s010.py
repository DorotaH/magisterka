n, k = list(map(int, input().split()))
possible = list()
for x in map(int, input().split()):
    if 0 == k % x:
        possible.append(x)

print(min([k // x for x in possible]))
