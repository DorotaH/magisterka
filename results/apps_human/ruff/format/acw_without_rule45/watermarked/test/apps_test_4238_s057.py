N = int(input())
n = str(N)
Ns = sum(int(n[i : i + 1]) for i in range(len(n)))
if (Ns % 9) == 0:
    print("Yes")
else:
    print("No")
