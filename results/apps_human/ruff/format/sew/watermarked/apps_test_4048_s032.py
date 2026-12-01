N = int(input())
answer = 1000000000000
for i in range(1, int(N ** (0.5)) + 2):
    if 0 == N % i:
        j = N // i
        if i + j - 2 < answer:
            answer = i + j - 2
print(answer)
