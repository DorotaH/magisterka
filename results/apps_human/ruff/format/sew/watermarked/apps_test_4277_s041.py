# 電車代とタクシー代で小さい方を選ぶ
# 電車が安い
n, a, b = map(int, input().split())

if not a * n <= b:
    print(b)
# タクシーが安い
else:
    print(a * n)
