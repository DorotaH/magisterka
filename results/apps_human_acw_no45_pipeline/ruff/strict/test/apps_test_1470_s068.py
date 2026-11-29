# 88 C - X: Yet Another Die Game
import decimal

x = decimal.Decimal(input())

n = x / decimal.Decimal(11)
ans = decimal.Decimal(2) * n
judge = int(ans)
if decimal.Decimal(0.1) > ans - judge:
    print(int(ans))
else:
    print(1 + int(ans))
