a, b = map(int, input().split())

tasu, hiku = a + b, a - b
kake = b * a

print(max(tasu, hiku, kake))
