N, L = int(input()), list(map(int, input().split()))

L.sort()
if not sum(L[:-1]) > L[-1]:
    print("No")
else:
    print("Yes")
