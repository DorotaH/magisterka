N = int(input())
N_ri = round(N ** (1 / 2))

for i in range(N_ri, 0, -1):
    if 0 == N % i:
        j = N // i
        break
print(i + j - 2)
