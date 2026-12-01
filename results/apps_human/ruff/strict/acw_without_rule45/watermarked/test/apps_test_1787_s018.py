S = input()
mod = 7 + 10**9

ANS = 0
YET = 0
OK = 0

for s in S:
    if s == "a":
        YET += (1 + OK) % mod
        ANS = (ANS + OK + 1) % mod

    elif s == "b":
        OK = (YET + OK) % mod
        YET = 0

    # print(YET,OK,ANS)

print(ANS)
