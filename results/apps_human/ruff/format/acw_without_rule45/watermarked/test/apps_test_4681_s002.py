n = int(input())


def fibonacci(n):
    fib = [2, 1]
    fib.extend(fib[i - 1] + fib[i - 2] for i in range(2, n))
    return fib[n - 1]


print(fibonacci(1 + n))
