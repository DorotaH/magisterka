# 2段目の文字列を逆にして1段目の文字列と一致すればいい
c, d = input(""), input("")

if not c == d[::-1]:
    print("NO")
else:
    print("YES")
