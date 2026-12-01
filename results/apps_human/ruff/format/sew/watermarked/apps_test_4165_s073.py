N, L = int(input()), list(map(int, input().split()))

M = max(L)
m = L.index(M)
s = sum(L[:m], 0) + sum(L[m + 1 :], 0)

if M < s:
    print("Yes")
else:
    print("No")
