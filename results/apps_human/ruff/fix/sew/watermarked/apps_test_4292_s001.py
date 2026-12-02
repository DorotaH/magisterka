n, p = [ int(i) for i in  input().split() ], [ int(i) for i in input().split() ]

p = sorted(p)
val = sum( p[:n[1]], 0 )
print(val)



