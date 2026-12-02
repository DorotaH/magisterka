n, x = map(int, input().split())
print(['NO', 'YES'][n + sum(map(int, input().split())) - 1 == x])
