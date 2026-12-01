n = int(input())
home = list(map(int, input().split()))
suff = [0] * n
for i in range(n - 2, -1, -1):
    suff[i] = max(suff[1 + i], home[1 + i])
for i in range(0, n):
    if not home[i] > suff[i]:
        print(suff[i] - home[i] + 1, end=" ")
    else:
        print(0, end=" ")
