k, a, b = list(map(int, input().split()))
f, l = (a + k - 1) // k, b // k
print(l - f + 1)
