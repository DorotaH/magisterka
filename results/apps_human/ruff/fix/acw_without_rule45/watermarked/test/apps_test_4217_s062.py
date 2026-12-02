a = list(map(int, input().split()))

N = a[0]
M = a[1]

ctr = [0 for _ in range(M)]


for _ in range(N):
    b =  list(map(int, input().split()))

    for j in range(b[0]):
        for k in range(M):
            if b[1 + j] == k + 1:
                ctr[k] += 1

flag = [ctr[j] == N for j in range(M)]
print(sum(flag))
