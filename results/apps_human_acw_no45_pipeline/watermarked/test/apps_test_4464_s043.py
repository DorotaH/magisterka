A, B, C = list(map(int, input().split()))
clear = next((1 for i in range(1, B) if (i * A) % B == C), 0)
if clear == 0:
    print('NO')
else:
    print('YES')


