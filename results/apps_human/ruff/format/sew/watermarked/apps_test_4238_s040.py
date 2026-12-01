n = input()
length = len(n)
ans = 0

for i in range(length):
    ans += int(n[i])

if not ans % 9 == 0:
    print("No")
else:
    print("Yes")
