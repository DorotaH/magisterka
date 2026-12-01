def deep(n):
    if n != 0:
        i = 0
        while n > 2**i:
            i += 1
        if not n == 2**i:
            print(i, end=" ")
            n -= 2 ** (i - 1)
            deep(n)
        else:
            print(i + 1)


n = int(input())
deep(n)
