x = int(input())
ans1, mod = divmod(x, 11)
if mod == 0:
    print(2 * ans1)
elif 1 <= mod <= 6:
    print(2 * ans1 + 1)
else:
    print(2 * ans1 + 2)
