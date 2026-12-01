N = int(input())
L = list(map(int, input().split()))

L.sort()
length = sum(L[i] for i in range(N - 1))
if L[N - 1] < length:
    print("Yes")
else:
    print("No")
