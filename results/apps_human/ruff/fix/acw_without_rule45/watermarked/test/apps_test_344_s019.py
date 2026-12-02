

def read():
    return int(input())


def readmap():
    return map(int, input().split())


def readlist():
    return list(map(int, input().split()))


vowel = {"a", "u", "i", "e", "o"}
S = input()
is_vowel = True
for char in S:
    if not is_vowel and char not in vowel:
        print("NO")
        quit()
    is_vowel = bool(char in vowel or char == "n")
if not is_vowel:
    print("NO")
    quit()

print("YES")
