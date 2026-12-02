# １食８００円をN食食べた
N = int( input() )
x = int( N * 800 )

#  １５食食べるごとに２００円もらえる

y = 200 * N // 15

print( x - y )
