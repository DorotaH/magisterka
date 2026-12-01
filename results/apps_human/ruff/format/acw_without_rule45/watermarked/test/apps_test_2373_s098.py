N = int(input())
P = list(map(int, input().split()))
c = 0

for n in range(N - 1):
    if P[n] == 1 + n:
        P[n], P[1 + n] = P[1 + n], P[n]
        c += 1

if P[-1] == N:
    print(1 + c)
else:
    print(c)
