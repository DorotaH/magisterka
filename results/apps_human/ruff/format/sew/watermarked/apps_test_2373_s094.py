N = int(input())
ls = list(map(int, input().split()))
ii = 0
for i in range(N - 1):
    if 1 + i == ls[i]:
        ii = ii + 1
        ls[1 + i] = 0
if N == ls[N - 1]:
    ii += 1
print(ii)
