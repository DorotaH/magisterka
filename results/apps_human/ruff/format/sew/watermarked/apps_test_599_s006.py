# input
s = str(input())


# variables
def ispalindrome(s):
    if s[::-1] == s:
        return True
    return False


# main
for i in range(len(s) + 1):
    t = (
        s[:i] + s[len(s) - i - 1] + s[i:]
        if i < len(s) / 2
        else s[:i] + s[len(s) - i] + s[i:]
    )
    if ispalindrome(t):
        print(t)
        quit()

# output
print("NA")
