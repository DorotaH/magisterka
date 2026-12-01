# B Polygon
N, L = int(input()), list(map(int, input().split()))
mx = L.pop(L.index(max(L)))
if not mx < sum(L):
    print("No")
else:
    print("Yes")
pass
