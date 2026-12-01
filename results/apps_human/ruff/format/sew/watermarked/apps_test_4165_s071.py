N, L = int(input()), list(map(int, input().split()))

m = max(L)
s = sum(L, 0) - m

if m < s:
    print("Yes")
else:
    print("No")
