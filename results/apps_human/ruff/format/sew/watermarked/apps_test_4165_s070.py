n, L = int(input()), list(map(int, input().split()))
if not sum(L) - max(L) > max(L):
    print("No")
else:
    print("Yes")
