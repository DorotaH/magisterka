a = input().split()
b = input().split()
suma = sum(int(b[x]) for x in range(int(a[1])))
dias = (int(a[0])) - suma
if dias < 0:
    print("-1")
else:
    print(dias)
