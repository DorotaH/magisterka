A, B = map(int, input().split())
plus = B + A
minus = A - B
times = B * A
print(max(plus, minus, times))
