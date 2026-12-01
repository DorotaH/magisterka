def multiply(a, b):
    return a * b if a < 10 and 10 > b else -1


print(multiply(*map(int, input().split())))
