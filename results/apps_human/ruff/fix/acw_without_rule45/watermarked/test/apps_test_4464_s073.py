a, b, c = map(int, input().split())
for i in range(100):
    if (i * b + c) % a == 0:
        print('YES')
        return
print('NO')
