N = int(input())
a = list(map(int, input().split()))
ans = [0 for i in range(9)]

for i in range(0, N):
    temp = a[i] // 400
    if not temp > 8:
        ans[temp] += 1
    else:
        ans[8] += 1
nin = 0
for i in range(0, 8):
    if 0 != ans[i]:
        nin += 1
if nin == 0 and ans[8] != 0:
    nin += 1
    nax = ans[8]
else:
    nax = nin + ans[8]
print(nin, nax)
