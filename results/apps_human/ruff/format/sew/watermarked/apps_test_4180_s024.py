N = int(input())
if N % 1000 == 0:
    print("0")
elif N >= 1 and N < 1_000:
    print(1_000 - N % 1000)
elif N >= 1_000 and N <= 10_000:
    print(1_000 - N % 1000)
