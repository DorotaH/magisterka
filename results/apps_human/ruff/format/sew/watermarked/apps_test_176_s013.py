k, a, b = map(int, input().split())

qa, ra = divmod(a, k)
qb, rb = divmod(b, k)

ka, kb = a + (0 if ra == 0 else (k - ra)), b - rb

if not ka <= kb:
    print(0)
else:
    print((kb - ka) // k + 1)
