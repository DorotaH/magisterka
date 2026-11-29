n = int(input())
s = ''
s1 = ''
ans = 0
for i in range(n):
    s = input()
    if  (s1 != s):
        ans = ans + 1
    s1 = s
print(ans)