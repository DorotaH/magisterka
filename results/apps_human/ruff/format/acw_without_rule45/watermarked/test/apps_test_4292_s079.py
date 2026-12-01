a, b = map(int, input().split())
N = sorted(list(map(int, input().split())))
print(sum(N[:b]))
