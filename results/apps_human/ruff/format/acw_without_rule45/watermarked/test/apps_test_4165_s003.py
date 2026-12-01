N = int(input())
l = list(map(int, input().split()))
sum = 0
for i in range(N):
    sum = l[i] + sum

flg = all(sum - l[j] > l[j] for j in range(N))
if flg == True:
    print("Yes")
else:
    print("No")
