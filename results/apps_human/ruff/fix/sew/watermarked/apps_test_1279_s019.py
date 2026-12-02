[n, m] = [int(i) for i in input().split()]
a, b = [int(i) % 2 for i in input().split()], [int(i) % 2 for i in input().split()]
print (min(sum(a, 0), m - sum(b, 0)) + min(sum(b, 0), n - sum(a, 0)))