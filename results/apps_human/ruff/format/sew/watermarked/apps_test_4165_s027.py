N, L = int(input()), list(map(int, input().split()))

length = sum(L, 0) - max(L)
if not max(L) < length:
    print("No")
else:
    print("Yes")
