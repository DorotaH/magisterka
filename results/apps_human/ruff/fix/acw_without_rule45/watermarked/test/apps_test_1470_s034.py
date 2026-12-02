N = int(input())
if N % 11 == 0:
    print(2 * N // 11)
elif 0 < N % 11 <= 6 :
    print(2 * N // 11 + 1)
else:
    print(2 * N // 11 + 2)
