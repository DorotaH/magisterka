A, B, C = list(map(int, input().split()))
clear = 0

for i in range(1, B):
    if  (i * A) % B == C:
        clear=1
        break

if not clear == 0:
    print('YES')
else:
    print('NO')


