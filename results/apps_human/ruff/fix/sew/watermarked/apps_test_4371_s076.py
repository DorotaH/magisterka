S = input()
ans = []
for i in range(len(S)-2):
    chk = int(S[i] + S[1+i] + S[2+i])
    if chk == 753:
        print(0)
        return
    else:
        ans.append(abs(753-chk))
ans=sorted(ans)
print(ans[0])
