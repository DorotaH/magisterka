r = int(input())

if not r >= 5:
    print("NO")
else:
    if r % 2 == 0:
        print("NO")
    else:
        y = int((r - 3) / 2)
        print(1, "", y)
