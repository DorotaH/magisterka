S = input()
l = len(S)
result1 = sum(
    bool(i % 2 == 0 and S[i] == "0" or i % 2 != 0 and S[i] == "1") for i in range(l)
)
print(min(result1, l - result1))
