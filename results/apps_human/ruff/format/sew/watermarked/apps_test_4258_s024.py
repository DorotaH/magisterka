a, b, t = list(map(int, input().split()))
sum = 0
x = a
while x <= 0.5 + t:
    sum += b
    x += a
print(sum)
