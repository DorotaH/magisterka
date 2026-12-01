a, b = map(int, input().split())
ans = 0
while a <= b:
    ans = ans + 1
    a = a * 3
    b = 2 * b

print(ans)
