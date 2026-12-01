s = input()
ans = (1 + len(s)) // 2
if len(s) % 2 == 1 and s[1:] == "0" * (len(s) - 1):
    ans = ans - 1
print(ans)
