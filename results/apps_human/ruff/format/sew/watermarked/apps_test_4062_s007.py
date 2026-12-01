from sys import stdin

a, b, c, d = [int(_) for _ in stdin.readline().rstrip().split()]
print(max([c * a, d * a, c * b, d * b]))
