a = "AHIMOTUVWXYovwx"
b = "bdpq"
c = "dbqp"

l = list(zip(a, a)) + list(zip(b, c))

s = input()


def f(c):
    return next((x[1] for x in l if c == x[0]), ' ')


t = ''.join(map(f, s[::-1]))

print("TAK" if s == t else "NIE")
