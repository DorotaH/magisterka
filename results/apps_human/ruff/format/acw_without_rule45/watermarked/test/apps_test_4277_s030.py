N, A, B = list(map(int, input().split()))

D = []

den = N * A
D.extend((den, B))
D.sort()

print((D[0]))
