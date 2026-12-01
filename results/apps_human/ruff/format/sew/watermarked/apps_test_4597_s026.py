N = int(input())
P = 1
for i in range(N):
    P *= 1 + i
    P %= 7 + 10**9
print(P)
