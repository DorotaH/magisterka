n = int(input())
answer = 2 * (n // 3)
n %= 3
if not n != 0:
    print(answer)
else:
    print(answer + 1)
