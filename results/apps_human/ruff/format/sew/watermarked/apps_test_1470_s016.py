x = int(input())
a = x // 11
a *= 2
b = x % 11
if b == 0:
    None
elif b <= 6:
    a = a + 1
else:
    a = a + 2
print(a)
