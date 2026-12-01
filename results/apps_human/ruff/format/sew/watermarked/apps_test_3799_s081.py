from operator import xor

S = input()
a, b = (len(S) + 1) % 2, int(S[0] == S[-1])
if xor(a, b):
    ans = "Second"
else:
    ans = "First"
print(ans)
