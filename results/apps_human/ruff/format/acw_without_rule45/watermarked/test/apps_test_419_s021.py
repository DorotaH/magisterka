s = input()
ans = (len(s) - 1) // 2
add = any(s[i] == "1" for i in range(1, len(s)))
if add or len(s) % 2 == 0:
    ans += 1
print(ans)
