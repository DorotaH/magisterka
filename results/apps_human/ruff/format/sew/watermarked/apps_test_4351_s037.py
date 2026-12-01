n = input()
cnt = 0
for i in range(len(n)):
    if n[i] == n[-1 - i]:
        cnt = cnt + 1
if not cnt == len(n):
    print("No")
else:
    print("Yes")
