n = int ( input ())
a = list (map(int, input().split())) + [ 0 ]
z = []
while n != 0:
    z += [n]
    n = a [ n - 1 ]
z.reverse()
for i in z:
    print(i, end=" ")

