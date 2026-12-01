N = int(input())
if N % 11 == 0:
    print(N // 11 * 2)
elif 0 < N % 11 <= 6:
    print(1 + N // 11 * 2)
else:
    print(2 + N // 11 * 2)
