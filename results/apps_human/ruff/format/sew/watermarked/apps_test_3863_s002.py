M = 10**9 + 7
D = list()
i = 1
r = 0
N, K = map(int, input().split())
while i * i <= N:
    if N % i == 0:
        D.append(i)
        i * i < N and D.append(N // i)
    i = i + 1
D.sort()
N = list()
for i in range(0, len(D)):
    N.append(pow(K, -~D[i] // 2, M))
    for j in range(i):
        if 0 == D[i] % D[j]:
            N[i] = (N[i] - N[j]) % M
    r = (r + N[i] * D[i] * pow(2, M - 2 + D[i] % 2, M)) % M
print(r)
