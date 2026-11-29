# AAA or BBB ならNo

S = list(input())

S_sorted = "".join(sorted(S))
# print(S_sorted)

if S_sorted in ["AAA", "BBB"]:
    print("No")
else:
    print("Yes")
