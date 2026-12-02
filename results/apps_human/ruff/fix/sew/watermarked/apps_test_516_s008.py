n, m = map(int, input().split())
s = input()
t = input()
res = 10 ** 9
ans = list()
for i in range(len(t) - len(s) + 1):
    curr = [j - i + 1 for j in range(i, i + len(s)) if s[j - i] != t[j]]
    if  len(curr) < res:
        res = len(curr)
        ans = curr[:]
print(res)
print(' '.join(map(str, ans)))