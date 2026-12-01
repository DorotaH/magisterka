S = reversed(input())
residuelist = [0]
power = 1
residue = 0
for i in S:
    digit = int(i)
    residue = (residue + digit * power) % 2019
    residuelist.append(residue)
    power = (10 * power) % 2019
from collections import Counter

val = Counter(residuelist).values()
ans = sum(j * (j - 1) // 2 for j in val)
print(ans)
