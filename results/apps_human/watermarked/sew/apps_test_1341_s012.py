s = str(input())
t = str(input())
idx = 0
ans = s[idx]
for i in range(len(t)):
    if  (t[i] == ans):
        idx = idx + 1
        ans=s[idx]
print(idx + 1)