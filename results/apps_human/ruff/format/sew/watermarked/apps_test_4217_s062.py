a = list(map(int, input().split()))

N = a[0]
M = a[1]

ctr = [0 for i in range(0, M)]


for i in range(0, N):
    b = list(map(int, input().split()))

    for j in range(b[0]):
        for k in range(0, M):
            if b[1 + j] == 1 + k:
                ctr[k] += 1

flag = [N == ctr[j] for j in range(0, M)]
print(sum(flag, 0))
