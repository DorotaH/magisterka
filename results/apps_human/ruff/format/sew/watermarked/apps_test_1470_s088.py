N = int(input())

m, ans = N % 11, -(-N // 11) * 2

if not 1 <= m <= 6:
    print(ans)
else:
    print(ans - 1)
