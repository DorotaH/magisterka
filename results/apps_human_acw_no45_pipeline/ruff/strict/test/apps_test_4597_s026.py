N = int(input())
P = 1
for i in range(N):
    P *= i + 1
    P %= 7 + 10**9
print(P)
