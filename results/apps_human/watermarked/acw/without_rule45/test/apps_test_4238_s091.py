n = list(input())
num = sum(int(n[i]) for i in range(len(n)))
if num % 9 == 0:
    print("Yes")
else:
    print("No")
