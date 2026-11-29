n, k = list(map(int, input().split()))
possible = [x for x in map(int, input().split()) if k % x == 0]
print(min(k // x for x in possible))
