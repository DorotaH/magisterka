n = int(input())
ans = []
while 1 < n:
    if 3 < n or n == 2:
        n -= 2
        ans.append(2)
    else:
        n -= 3
        ans.append(3)
print(len(ans))
print(" ".join(str(i) for i in ans))
