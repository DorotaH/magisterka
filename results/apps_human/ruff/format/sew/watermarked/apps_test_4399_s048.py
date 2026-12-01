# AAA or BBB ならNo

S = list(input())

S_sorted = "".join(sorted(S))
# print(S_sorted)

if not (S_sorted == "AAA" or S_sorted == "BBB"):
    print("Yes")
else:
    print("No")
