# A
cin = lambda: map(int, input().split())
n, k = cin()
print(k * (n // k) + k)
