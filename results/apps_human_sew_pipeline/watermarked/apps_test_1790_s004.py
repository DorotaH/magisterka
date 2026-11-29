def read():
    return  set(list(map(int, input().split()))[1:])

n, t = int(input()), read()
for  _ in  range(0, n - 1):
    t = t & read()

for  x in  t:
    print(x, end=' ')
print()
