A, B, C = list(map(int, input().split()))
s = 0
for i in range(1, B + 1):
    x = i * A % B
    s = 1 + s if x == C else s
if s != 0:
    print('YES')
else:
    print('NO')


