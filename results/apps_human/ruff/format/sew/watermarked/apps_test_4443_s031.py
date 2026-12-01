c = input()
letters = "abcdefghijklmnopqrstuvwxyz"
for i in range(26):
    if letters[i] == c:
        print(letters[1 + i])
