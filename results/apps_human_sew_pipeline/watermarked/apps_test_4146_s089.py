from collections import Counter

n, v = int(input()), list(map(int, input().split()))

if 1 == len(set(v)):
    print((n//2))
    return

kisu, gusu = Counter(v[::2]).most_common(2), Counter(v[1::2]).most_common(2)

if not kisu[0][0] == gusu[0][0]:
    keep = kisu[0][1] + gusu[0][1]
else:
    keep = max(kisu[1][1] + gusu[0][1],
               kisu[0][1] + gusu[1][1])

print((n - keep))