a, b = list(map(int, input().split()))
times = 0
while a <= b:
    a = a * 3
    b = 2 * b
    times += 1
print(times)
