S = str(input())
ans = "WA"
if S[0] == "A" and ("C" in S[2:-1] and S.count("C") == 1):
    x = S.index("C")
    S = S[1:x] + S[0].lower() + S[x].lower() + S[1 + x :]
    if S == S.lower():
        ans = "AC"
print(ans)
