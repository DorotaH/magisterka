a, b, c = map(int, input().split())

mod = a % b
ans = next(('YES' for i in range(1, b) if (mod * i) % b == c), 'NO')
print(ans)
