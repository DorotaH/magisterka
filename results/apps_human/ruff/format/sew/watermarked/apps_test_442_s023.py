h = int(input())

if 0 == h % 2:
    print("NO")
    return
if h < 5:
    print("NO")
    return
else:
    print(1, (h // 2 - 1))
