N = str(input())
num = list(N)
natural_num = list(map(int, num))
K = len(natural_num)
L_num = sum(natural_num[i] for i in range(K))
ans = L_num % 9
if ans == 0:
    print("Yes")
else:
    print("No")
