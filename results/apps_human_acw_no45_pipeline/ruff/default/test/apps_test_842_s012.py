import sys

s = input()
ans = "".join(s[i] for i in range(len(s)))
print(ans + ans[::-1])
