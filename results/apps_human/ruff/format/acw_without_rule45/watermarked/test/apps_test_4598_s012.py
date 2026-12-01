n = int(input())


def factorial(i: int):
    return 1 if i == 1 else i + factorial(i - 1)


print((factorial(n)))
