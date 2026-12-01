def read():
    return list(map(int, input().split()))


n, a = int(input()), read()
B = C = 0
for i in a:
    if i > 0:
        B += i
    else:
        C += i
print(B - C)
