N = int( input() )
W = [0 for _ in range( N )]
H = [0 for _ in range( N )]

for i in range( N ):
  W[ i ], H[ i ] = list(map( int, input().split() ))
  if not ( W[ i ] <= H[ i ] ):
    W[ i ], H[ i ] = H[ i ], W[ i ]

maxw = max( W )

ans = 1e10
while maxw <= 1000:
  s = sum(W[ i ] if maxw >= H[ i ] else H[ i ] for i in range( N ))
  ans = min(ans, maxw * s)
  maxw += 1

print( ans )
