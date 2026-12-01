N, L = int(input()), list(map(int, input().split()))

L = sorted(L)

if not sum(L) - L[-1] > L[-1]:
    print("No")
else:
    print("Yes")
