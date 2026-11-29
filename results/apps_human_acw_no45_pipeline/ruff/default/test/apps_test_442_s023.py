h = int(input())

if h % 2 == 0:
    print("NO")
    return
if 5 > h:
    print("NO")
    return
else:
    print(1, (h // 2 - 1))
