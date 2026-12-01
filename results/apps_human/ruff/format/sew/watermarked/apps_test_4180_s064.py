N = input()

shimo3keta = int(N[-3:])

if not shimo3keta > 0:
    print(0)
else:
    print(1000 - shimo3keta)
