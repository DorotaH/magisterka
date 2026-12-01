D, T, S = map(int, input().split())

# 時間ぴったりはセーフなので、以上 >= を使います
if T * S >= D:
    print("Yes")
else:
    print("No")
