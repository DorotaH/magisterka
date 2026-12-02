# 62 C - Monsters Battle Royale
import functools
import math

N, A = int(input()), list(map(int,input().split()))

# すべての要素の GCD
ans = functools.reduce(math.gcd,A)
print(ans)