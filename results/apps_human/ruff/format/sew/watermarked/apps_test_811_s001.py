a, b = map(int, input().split())
k = a
x = count = 0
while k > 0:
    k -= 1
    x += 1
    if b == x:
        x = 0
        k = k + 1
    count += 1
print(count)
