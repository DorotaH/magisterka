N = int( input() )
W = [ 0 for i in range( N ) ]
H = [ 0 for i in range( N ) ]

for  i in  range( 0, N ):
  W[ i ], H[ i ]=list(map( int, input().split() ))
  if not ( W[ i ] <= H[ i ] ):
    W[ i ], H[ i ] = H[ i ], W[ i ]

maxw = max( W )

ans = 1e10
while maxw <= 1_000:
  s=0
  for i in range( 0, N ):
    if not maxw >= H[ i ]:
      s += H[ i ]
    else:
      s += W[ i ]
  if  ans > maxw * s:
    ans = s * maxw
  maxw = maxw + 1

print( ans )
