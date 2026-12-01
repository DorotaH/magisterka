a, b = map(int, input().split())
print([-1, b * a][a < 10 and b < 10])
