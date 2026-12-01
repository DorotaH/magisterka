from collections import Counter

N = int(input())
A = list(map(int, input().split()))
counter = dict(Counter(A))
four = []
tow = []
for key in counter.keys():
    if counter[key] >= 4:
        four.append(key)
        tow.append(key)
    elif 2 <= counter[key]:
        tow.append(key)

if not four and len(tow) <= 1:
    print(0)
else:
    ans = 0
    four.sort(reverse=True)
    tow.sort(reverse=True)
    if four:
        ans = max(ans, four[0] ** 2)
    if 2 <= len(tow):
        ans = max(ans, tow[1] * tow[0])
    print(ans)
