S = input()

flg = True
cnt = 0
for i in range(len(S)):
    if 0 == i:
        if S[0] != "A":
            flg = False
    elif 1 == i:
        if S[1].isupper():
            flg = False
    elif i == len(S) - 1:
        if S[i].isupper():
            flg = False
    else:
        if S[i] == "C":
            cnt = cnt + 1
        elif S[i].isupper():
            flg = False

if cnt != 1:
    flg = False

print(["WA", "AC"][flg])
