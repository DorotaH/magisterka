N = int(input())
if N % 1000 == 0:
    print("0")
elif 0 != N % 1000:
    N2 = 1000 + N // 1000 * 1000
    print(N2 - N)
