import sys

S = input().strip()
if S[0] != "A":
    print("WA")
    return

count = sum(bool(char == "C")
        for char in S[2:-1])
if count != 1:
    print("WA")
    # print("here")
    return

for char in S[1:]:
    if char.isupper() and char != "C":
        print("WA")
        # print("here2")
        return

print("AC")
