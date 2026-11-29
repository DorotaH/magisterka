s = input().split(",")
res = "".join(" " + s[i] for i in range(2))
res += s[-1]
print(res)
