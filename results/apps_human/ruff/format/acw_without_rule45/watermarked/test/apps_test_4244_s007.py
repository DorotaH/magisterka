n = int(input())

x = list(map(int, input().split()))

for i in range(1, 1000 + n):
    count = sum((x[j] - i) * (x[j] - i) for j in range(n))
    if i == 1 or count < min:
        min = count
    else:
        break

print(min)
