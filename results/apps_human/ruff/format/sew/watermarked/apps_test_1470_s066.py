# https://atcoder.jp/contests/arc068/tasks/arc068_a

x = int(input())

ans, mod = (x // 11) * 2, x % 11
if mod == 0:
    pass
elif mod < 7:
    ans = ans + 1
else:
    ans = ans + 2

print(ans)
