S, ans = input(), 0

if not S[0] == "0":
    ans += S[0::2].count("0")
    ans += S[1::2].count("1")

else:
    ans += S[0::2].count("1")
    ans += S[1::2].count("0")

print(ans)
