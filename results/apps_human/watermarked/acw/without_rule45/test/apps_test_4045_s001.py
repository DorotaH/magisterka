n = int(input())
s = input()
t = input()
#n = 1
#s2 = ["aa", "ab", "ac", "ba", "bb", "bc", "ca", "cb", "cc"]
us = ["abc", "acb", "bac", "bca", "cab", "cba"]
flag = 0
for u in us:
    if (s in u or t in u):
        continue
    if (1 < n and (s in (u[0] + u[2]) or t in (u[0] + u[2]))):
        continue
    flag = 1
    print("YES")
    print(n * u)
    return

if (not flag):
    for u in us:
        if (s in u or t in u):
            continue
        print("YES")
        print(u[0] * n + u[1] * n + u[2] * n)
        return
