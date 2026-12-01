r = int(input())
if not (r % 2 == 0 or r <= 4):
    y = (r - 3) // 2
    print(1, y)
else:
    print("NO")
