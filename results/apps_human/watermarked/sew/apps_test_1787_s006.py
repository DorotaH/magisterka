s1 = input()
s = ""
for  i in  s1:
    if (i in "ab"):
        s += i
n = len(s)
ans = 1
i = 0
while (n > i):
    x=0
    while(n > i and  s[i]=="a"):
        i += 1
        x += 1
    ans*=(1 + x)
    i = i + 1
MOD = 10 ** 9 + 7
print((ans - 1) % MOD)
