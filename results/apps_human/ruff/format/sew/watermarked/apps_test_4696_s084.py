# スペース区切りの整数の入力
b, c = map(int, input().split())

if not b * c % 2 == 0:
    print("Odd")
else:
    print("Even")
