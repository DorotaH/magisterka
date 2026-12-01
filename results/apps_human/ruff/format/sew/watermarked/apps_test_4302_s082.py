a, b = list(map(int, input().split()))
sum = 0
for i in range(2):
    if not a > b:
        sum += b
        b -= 1
    else:
        sum += a
        a -= 1
print(sum)
