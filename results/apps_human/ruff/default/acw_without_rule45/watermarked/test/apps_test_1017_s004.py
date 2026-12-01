n = int(input())
answer = 2 * (n // 3)
n = n % 3
if n != 0:
    print(1 + answer)
else:
    print(answer)
