N, L = int(input()), sorted(list(map(int, input().split())))
print("Yes" if L[-1] < sum(L, 0) - L[-1] else "No")
