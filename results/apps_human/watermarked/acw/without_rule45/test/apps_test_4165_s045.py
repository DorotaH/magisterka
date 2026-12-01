N = int(input())
L = list(map(int, input().split()))

theory = ((sum(L) - max(L)) > max(L))

if theory:
    print("Yes")
else:
    print("No")
