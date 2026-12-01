N, L = int(input()), list(map(int, input().split()))
m = max(L)
L.pop(L.index(max(L)))
if not m < sum(L):
    print("No")
else:
    print("Yes")
