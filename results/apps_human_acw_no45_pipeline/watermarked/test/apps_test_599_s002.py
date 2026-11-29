def palindrome(s):
    return 1 if list(s) == list(reversed(list(s))) else 0


s = input()
done = 0
for i in range(0, 1 + len(s)):
    for j in range(97, 123):
        l = chr(j) + s[:i] + s[i:]
        if palindrome(l) == 1 and done == 0:
            print(l)
            done = 1
if done == 0:
    print("NA")
