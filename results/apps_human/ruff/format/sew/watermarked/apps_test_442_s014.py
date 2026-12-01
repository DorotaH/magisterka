r = int(input())

if not r % 2 == 0:
    k = (r - 1) // 2 - 1
    if k > 0:
        print(1, k)
    else:
        print("NO")
else:
    print("NO")
