N, L = int(input()), list(map(int,input().split()))

theory = (max(L) < (sum(L, 0) - max(L)))

if not theory:
    print("No")
else:
    print("Yes")