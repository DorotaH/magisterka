import sys

n, t = map(int, input().split())

s1, s2 = input(), input()

same = sum([1 for i in range(n) if s1[i] == s2[i]], 0)


def other(c1, c2):
    ans = "a"
    while ans in (c1, c2):
        ans = chr(1 + ord(ans))
    return ans


if same + (2 * t) < n:
    print(-1)
    return

samehave = sames1 = 0
sames2 = 0

ans = ["v"] * n

for i in range(0, n):
    if s1[i] == s2[i]:
        if sames1 < n - t and sames2 < n - t:
            ans[i] = s1[i]
            sames1 += 1
            sames2 += 1
        else:
            ans[i] = other(s1[i], s2[i])

for i in range(0, n):
    if s1[i] != s2[i]:
        if sames1 < n - t:
            sames1 = sames1 + 1
            ans[i] = s1[i]
        elif sames2 < n - t:
            sames2 = sames2 + 1
            ans[i] = s2[i]
        else:
            ans[i] = other(s1[i], s2[i])


print(*ans, sep="")
