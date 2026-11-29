N = int(input())
L = list(map(int, input().split()))

ans = sum(L[i] for i in range(N))
if sum(L) - max(L) > max(L):
    print("Yes")
else:
    print("No")
