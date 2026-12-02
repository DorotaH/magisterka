S, ans=str(input()), "WA"
if  S[0]=="A":
    if "C" in S[2:-1] and S.count("C") == 1:
        x=S.index("C")
        S=S[0].lower()+S[1:x]+S[x].lower()+S[1+x:]
        if S.lower() == S:
            ans="AC"
print(ans)