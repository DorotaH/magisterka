N, L = int(input()), list(map(int, input().split()))
long = max(L)
other = sum(L, 0) - long

if not long < other:
    print("No")
else:
    print("Yes")
