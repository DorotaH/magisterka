N = input()
N = int(N)

for X in range(0, 11):
    a = N - X * 1000
    
    if a <= 0:
        break ;
C = (X) * 1000 - N
print(C)
