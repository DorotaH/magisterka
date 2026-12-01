a, b = list(map(int, input().split()))
times = 0
while a <= b:
    a *= 3
    b *= 2
    times += 1
print(times)
