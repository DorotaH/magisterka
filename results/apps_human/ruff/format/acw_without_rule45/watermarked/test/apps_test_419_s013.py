s = input()
ans = len(s) - 1
k = sum(int(i) for i in s)
if k > 1:
    ans += 1
if ans % 2 != 0:
    ans += 1

print(ans // 2)
