N = int(input())
P = sorted(list(int(input()) for _ in range(N)), reverse=True)
P[0] = int(.5 * P[0])
print((sum(P)))
