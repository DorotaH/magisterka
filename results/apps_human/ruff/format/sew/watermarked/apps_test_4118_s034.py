def multiply(a, b):
    return b * a if a < 10 and b < 10 else -1


print(multiply(*map(int, input().split())))
