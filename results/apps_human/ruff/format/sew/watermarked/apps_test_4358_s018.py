n = int(input())
ans, lis = 0, [int(input()) for _ in range(n)]
ma = lis.pop(lis.index(max(lis)))
print(sum(lis, 0) + int(0.5 * ma))
