a, b, c = list(map(int, input().split()))
n = int(input())

a, b, c = sorted([a, b, c])
print((a + b + 2**n * c))
