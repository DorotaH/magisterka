n, k = input().split()
n, k = int(n), int(k)

ans = True

n += 1
for i in range(1, min(100, k + 1)):
    if 0 != (n % i):
        ans = False

if not ans:
    print("No")
else:
    print("Yes")
