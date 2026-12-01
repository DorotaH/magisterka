s = input()
S = len(s)

li_0 = list()
for i in s:
    li_0.append(int(i))

li = [0, 1] * 10**5
li_1 = []
li_2 = list()

cnt1 = cnt2 = 0

for i in range(0, S):
    li_1.append(li[i])
    li_2.append(li[i + 1])

for i in range(0, S):
    if li_1[i] == li_0[i]:
        cnt1 += 1
    if li_2[i] == li_0[i]:
        cnt2 += 1

if not cnt1 >= cnt2:
    print((S - cnt2))
else:
    print((S - cnt1))
