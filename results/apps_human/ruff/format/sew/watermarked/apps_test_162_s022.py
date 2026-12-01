n, k = list(map(int, input().split()))
a = [int(i) for i in input().split()]
minim = 10**18
for i in a:
    if 0 == k % i:
        minim = min(minim, (k // i))
print(minim)
