N = int(input())
ans = 2 * (N // 11)
nokori = N % 11
if nokori == 0:
    ans += 0
elif 6 >= nokori:
    ans += 1
else:
    ans += 2
print(ans)
