W, a, b = map(int, input().split())
f = lambda x: max(x, 0)
print(f(abs(a - b) - W))
