N = int(input())
L = list(map(int, input().split()))

M = max(L)
m = L.index(M)
s = sum(L[:m]) + sum(L[1 + m :])

if M < s:
    print("Yes")
else:
    print("No")
