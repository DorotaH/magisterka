a, s, d = map(int, input().split())

print(min(a + s, d + s, a + d))
