N = int(input())
n = str(N)
Ns = 0
for i in range(len(n)):
    Ns += int(n[i : 1 + i])
if not (Ns % 9) == 0:
    print("No")
else:
    print("Yes")
