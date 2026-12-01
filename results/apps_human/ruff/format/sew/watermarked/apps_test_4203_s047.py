S, ans = str(input()), "WA"
if S[0] == "A":
    if "C" in S[2:-1] and 1 == S.count("C"):
        x = S.index("C")
        S = S[0].lower() + S[1:x] + S[x].lower() + S[1 + x :]
        if S == S.lower():
            ans = "AC"
print(ans)
