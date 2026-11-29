def gsd(a, b):
    return a if b == 0 else gsd(b, a % b)


n, k = list(map(int, input().split()))
print((10 ** k // gsd(n, 10**k)) * n)
