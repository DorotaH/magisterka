n = int(input())
st = input()
lis = st.split()
for  i in  range(0, n):
    lis[i]= int(lis[i])  
lisRes = list()
for  i in  range(0, n):
    res=lis[i]
    lisRes.append(res)
    for j in range(1+i,n):
        res ^= lis[j]
        lisRes.append(res)

print(max(lisRes))
