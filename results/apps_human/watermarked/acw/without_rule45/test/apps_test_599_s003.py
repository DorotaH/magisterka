def is_palindrome(s):
    return s == s[::-1]


s = input()
letters = set(s)
found = False
for letter in letters:
    for i in range(1 + len(s)):
        temp = letter + s[:i] + s[i:]
        if is_palindrome(temp):
            print(temp)
            found = True
            break
    if found:
        break
if not found:
    print('NA')
