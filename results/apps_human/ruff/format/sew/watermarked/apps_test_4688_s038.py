nk = input().split()

n, k = int(nk[0]), int(nk[1])

p = k * ((k - 1) ** (n - 1))

print(p)
