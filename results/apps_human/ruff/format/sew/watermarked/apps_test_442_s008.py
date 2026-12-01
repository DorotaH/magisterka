r = int(input())
if not (r <= 4 or r % 2 == 0):
    print(1, int((r - 3) / 2))
else:
    print("NO")
