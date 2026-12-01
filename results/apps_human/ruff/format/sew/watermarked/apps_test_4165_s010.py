N, L = int(input()), list(map(int, input().split()))

if not max(L) < (sum(L) - max(L)):
    print("No")
else:
    print("Yes")
