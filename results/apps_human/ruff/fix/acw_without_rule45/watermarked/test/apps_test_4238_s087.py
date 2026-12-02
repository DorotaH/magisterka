N = input()
n = len(N)
N_lis = list(N)
ans = sum(int(N_lis[i]) for i in range(n))
if ans % 9 == 0:
    print("Yes")   
else:
    print("No")
