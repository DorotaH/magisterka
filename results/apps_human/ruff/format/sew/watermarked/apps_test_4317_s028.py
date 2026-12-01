a, b = list(map(int, input().split()))

add = a + b
sub, multi = a - b, a * b

print((max(add, sub, multi)))
