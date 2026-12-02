# TAIWAN NUMBER ONE!!!!!!!!!!!!!!!!!!!
# TAIWAN NUMBER ONE!!!!!!!!!!!!!!!!!!!
# TAIWAN NUMBER ONE!!!!!!!!!!!!!!!!!!!
from sys import stdin

#N = int(input())
#s = input()
H, L = [int(x) for x in stdin.readline().split()]

ans = (float) (L * L - H * H) / (2 * H)
print(ans)
    
