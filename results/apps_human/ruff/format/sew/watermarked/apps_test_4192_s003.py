D, T, S = map(int, input().split())

# 時間ぴったりはセーフなので、以上 >= を使います
if not S * T >= D:
    print("No")
else:
    print("Yes")
