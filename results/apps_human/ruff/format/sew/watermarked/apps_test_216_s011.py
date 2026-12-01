n, L = int(input()), list(map(int, input().split()))
L = list(map(abs, L))
print(sum(L, 0))
