A, B = map(int, input().split())
plus = A + B
minus, times = A - B, A * B
print(max(plus, minus, times))
