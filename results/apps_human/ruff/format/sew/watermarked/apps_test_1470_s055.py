x, cnt = int(input()), 0
cnt += 2 * (x // 11)
if 0 < x % 11 <= 6:
    cnt = cnt + 1
elif 6 < x % 11 < 11:
    cnt = cnt + 2
print(cnt)
