N = int(input())

m = N % 11
ans = 2 * -(-N // 11)

if 1 <= m <= 6:
    print(ans - 1)
else:
    print(ans)
