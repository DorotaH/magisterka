S = input()
count = sum(
    bool(i % 2 == 0 and S[i] == "0" or i % 2 != 0 and S[i] == "1")
    for i in range(len(S))
)
print((min(len(S) - count, count)))
