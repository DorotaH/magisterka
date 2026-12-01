N, L = int(input()), tuple(map(int, input().split()))
print("Yes" if sum(L, 0) - max(L) > max(L) else "No")
