n = int(input())
print(n // 2)
if (n % 2 == 0):
    print((n // 2) * '2 ')
else:
    print('3 ' + (n // 2 - 1) * '2 ')
