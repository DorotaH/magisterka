a = int(input())
ans = 1
k = 4
for i in range(a - 1):
    ans += k
    k += 4
if not a == 0:
    print(ans)
else:
    print(0)
