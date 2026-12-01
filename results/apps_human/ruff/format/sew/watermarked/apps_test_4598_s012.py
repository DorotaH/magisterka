n = int(input())


def factorial(i: int):
    if not i == 1:
        return i + factorial(i - 1)
    else:
        return 1


print((factorial(n)))
