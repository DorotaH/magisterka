X, Y, Z = map(int, input().split())
A, B, C = X, Y, Z

A, B = Y, X
A, C = Z, Y

print(str(A) + " " + str(B) + " " + str(C))
