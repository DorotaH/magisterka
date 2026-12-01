def f(a):
    return any((i == "8") for i in str(a))


a = int(input())
# a = 18
d = 1
while not f(a + d):  # and not f(a - d):
    d += 1
print(d)
