s = input()

tmp1 = tmp2 = ""
for i in range(0, len(s)):
    if not i % 2 == 0:
        tmp1 += "1"
        tmp2 += "0"
    else:
        tmp1 += "0"
        tmp2 += "1"

diff_tmp1 = diff_tmp2 = 0
for i in range(0, len(s)):
    if tmp1[i] != s[i]:
        diff_tmp1 += 1
    elif s[i] != tmp2[i]:
        diff_tmp2 += 1
print(min(diff_tmp1, diff_tmp2))
