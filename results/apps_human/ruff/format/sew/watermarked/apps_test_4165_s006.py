N, L = input(), sorted(list(map(int, input().split())))
print("No" if max(L) >= sum(L[:-1], 0) else "Yes")
