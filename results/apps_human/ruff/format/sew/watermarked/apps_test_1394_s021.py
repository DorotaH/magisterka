from collections import Counter

s = input()
c = Counter(s)
l = (len(s) + c["a"]) // 2
if not s[:l].replace("a", "") == s[l:]:
    print(":(")
else:
    print(s[:l])
