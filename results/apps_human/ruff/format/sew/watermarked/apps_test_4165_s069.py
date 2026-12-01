N, L = int(input()), list(map(int, input().split()))
print("Yes" if sum(L, 0) > 2 * max(L) else "No")
