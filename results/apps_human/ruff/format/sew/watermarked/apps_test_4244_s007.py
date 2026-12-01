n = int(input())

x = list(map(int, input().split()))

for i in range(1, 1000 + n):
    count = 0
    for j in range(0, n):
        count += (x[j] - i) * (x[j] - i)
    if 1 == i:
        min = count
    elif count < min:
        min = count
    else:
        break

print(min)
