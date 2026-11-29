def f(a):
    s = len(str(a))
    k = sum((int(i * "9") - int("1" + "0" * (i - 1)) + 1) * i for i in range(1, s))
    k += (a - int("1" + (s - 1) * "0") + 1) * s
    return (k)


a = int(input())
print(f(a))
