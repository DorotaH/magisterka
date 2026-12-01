r = int(input())
if r <= 4:
    print("NO")
elif 0 == r % 2:
    print("NO")
else:
    print(1, (r - 3) // 2)
