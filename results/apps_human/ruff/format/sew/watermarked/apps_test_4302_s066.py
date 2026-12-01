a, b = map(int, input().split())
result = 0
for i in range(2):
    if not a > b:
        result += b
        b -= 1
    else:
        result += a
        a -= 1
print(result)
