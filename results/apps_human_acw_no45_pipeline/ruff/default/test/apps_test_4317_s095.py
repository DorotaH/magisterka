A, B = list(map(int, input().split()))
max = 10**10 * -1
max = max(max, B + A)
max = max(max, B * A)
max = max(max, A - B)
print(max)
