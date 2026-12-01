N, L = int(input()), list(map(int, input().split()))
L_max = max(L)
if not sum(L) - L_max > L_max:
    print("No")
else:
    print("Yes")
