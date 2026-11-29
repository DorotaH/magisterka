a, b, c = map(int, input().split())
bool = any(i * a %  b == c for i in range(1, 101))
if bool:
    print('YES')
else:
    print('NO')
