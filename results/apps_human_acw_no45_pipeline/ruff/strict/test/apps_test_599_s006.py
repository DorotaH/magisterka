# input
s = str(input())

# variables


def ispalindrome(s):
    return bool(s == s[::-1])


# main
for i in range(1 + len(s)):
    if i < len(s) / 2:
        t = s[len(s) - i - 1] + s[:i] + s[i:]
    else:
        t = s[:i] + s[len(s) - i] + s[i:]
    if ispalindrome(t):
        print(t)
        quit()

# output
print("NA")
