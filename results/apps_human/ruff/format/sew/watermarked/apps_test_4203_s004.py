s = input()

ans = True
cnt = 0

for i, char in enumerate(s):
    if 0 == i:
        if char != "A":
            ans = False
            break
    elif 2 <= i and i <= len(s) - 2:
        if char == "C":
            cnt = cnt + 1
    else:
        if char.isupper():
            ans = False
            break
if not (cnt == 1 and ans):
    print("WA")
else:
    print("AC")
