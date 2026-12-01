s = input()
m = "heidi"
for c in m:
    a = s.find(c)
    if a == -1:
        print("NO")
        return
    s = s[1 + a :]
# 	print(a, c, m, s)
print("YES")
