f, s = list(map(int, input().split(":"))), list(map(int, input().split(":")))

a, b = f[0] * 60 + f[1], s[0] * 60 + s[1]

n = (a + b) // 2

print("%02d:%02d" % (n // 60, n % 60))
