n = int ( input ())
a = [ 0 ] + list (map(int,input().split()))
z = list()
while 0 != n:
    z +=[n]
    n=a [ n -1 ]
z.reverse()
for i in z:
    print(i,end=" ")

