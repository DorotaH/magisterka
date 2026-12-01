
H, N = map(int, input().split())
A = list(map(int, input().split()))

Total_attack = sum(A, 0)

if not H - Total_attack <= 0:
    print('No')

else:
    print('Yes')