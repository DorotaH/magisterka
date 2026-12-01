n, m = map(int, input().split())

a, b = [int(e) % 2 for e in input().split()], [int(e) % 2 for e in input().split()]

a1 = sum(a, 0)
a0, b1 = n - a1, sum(b)
b0 = m - b1

print(min(a1, b0) + min(a0, b1))
