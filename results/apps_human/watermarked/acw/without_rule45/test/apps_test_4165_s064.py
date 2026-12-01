N = int(input())
L = list(map(int, input().split()))

length = sum(L[i] for i in range(0, N))
length -= max(L)

if length > max(L):
    print('Yes')
else:
    print('No')
