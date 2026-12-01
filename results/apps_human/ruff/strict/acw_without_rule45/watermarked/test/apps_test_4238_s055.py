n = list(input())
ans = sum(int(n[i]) for i in range(len(n)))
if ans % 9 == 0:
    print("Yes")
else:
    print("No")
