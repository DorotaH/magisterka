N = int(input())

ans = 2 * N
i = 1
while N >= i**2:
    if N % i == 0:
        ans = min(ans, i + N // i)
    # print(ans,i+N//i)
    i += 1

print(ans - 2)
