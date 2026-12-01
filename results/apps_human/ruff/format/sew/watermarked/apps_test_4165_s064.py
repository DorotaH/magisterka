N = int(input())
L = list(map(int, input().split()))

length = 0

for i in range(N):
    length += L[i]

length -= max(L)

if not max(L) < length:
    print("No")
else:
    print("Yes")
