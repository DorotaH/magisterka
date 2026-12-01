s = input()
n = len(s) // 2

flg = all(s[i] == s[-i - 1] for i in range(n))
print("Yes") if flg else print("No")
