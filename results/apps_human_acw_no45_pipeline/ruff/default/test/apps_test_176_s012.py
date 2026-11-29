k, a, b = map(int, input().split())
a += 10**18 * k + k
b += 10**18 * k + k
print(b // k - (a - 1) // k)
