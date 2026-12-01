a = int(input())
b = str(a)
c = list(map(int, b))
d = sum(c, 0)
if not d % 9 == 0:
    print("No")
else:
    print("Yes")
