n = list(input())
ans = 0
for i in range(len(n)):
    ans += int(n[i])
if not ans % 9 == 0:
    print("No")
else:
    print("Yes")
