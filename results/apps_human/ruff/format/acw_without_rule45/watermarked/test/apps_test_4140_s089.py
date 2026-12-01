S = input()
A = S[1::2].count("0") + S[::2].count("1")
B = S[::2].count("0") + S[1::2].count("1")

print(min(A, B))
