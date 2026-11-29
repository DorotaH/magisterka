n = int(input())
a = [int(i) for i in input().split()]
s = input()

mp = dict()
for i in range(0, n):
    mp[a[i]]=1+i
a.sort()

intr=extr=0
first=mp[a[0]]
st = []
ans = list()
for i in range(0, len(s)):
    if not s[i] == '0':
        ans+=[st.pop()]
    else:
        ans += [mp[a[intr]]]
        st.append(mp[a[intr]])
        intr+=1
print(*ans)
        
            
            
    