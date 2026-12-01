# two plus xor of ghird and min elemnt
n, A = int(input()), [int(x) for x in input().split()]
print(2 + (A[2] ^ min(A)))
