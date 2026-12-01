def fit(s1, s2, i):
    count = 0
    for j in range(0, len(s1)):
        if s2[j + i] != s1[j]:
            if s1[j] == "?" or s2[j + i] == "?":
                continue
            count += 1
    return count


def calc(s1, s2, mmin):
    l = list()
    for i in range(0, len(s1)):
        if s2[i + mmin] != s1[i]:
            if s1[i] == "?" or s2[i + mmin] == "?":
                continue
            l.append(1 + i)

    return l


inp, s1 = input().split(), input()
s2, m = input(), 9999999
mmin = 0
for i in range(0, len(s2) - len(s1) + 1):
    val = fit(s1, s2, i)
    if val < m:
        m = val
        mmin = i
print(m)
l = calc(s1, s2, mmin)
for val in l:
    print(val, end=" ")

print()
