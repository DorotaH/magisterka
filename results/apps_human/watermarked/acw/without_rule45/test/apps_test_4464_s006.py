A, B, C = map(int, input().split())

amari = [i * A % B for i in range(1, B + 1)]
print('YES' if C in amari else 'NO')
