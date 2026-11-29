x = [int(input()) for i in range(5)]
tmp1 = []
for  i in  range(0, 5):
    tmp2=str(x[i])
    tmp1.append(int(tmp2[-1]))
for  i in  range(0, 5):
    if 0 == tmp1[i]:
        tmp1[i] = 10
m = tmp1.index(min(tmp1))
ans = 0
for  i in  range(0, 5):
    if m == i:
        continue
    elif 10 == tmp1[i]:
        ans+=x[i]
    else:
        ans += (x[i] + (10 - tmp1[i]))
print(ans + x[m])
