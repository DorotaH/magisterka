x = int(input())
ans1, mod = divmod(x, 11)
if mod == 0:
    print(ans1 * 2)
elif 1 <= mod <= 6:
    print(1 + ans1 * 2)
else:
    print(2 + ans1 * 2)
