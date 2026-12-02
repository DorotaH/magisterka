

def read():
    return  int(input())


def readmap():
    return  map(int, input().split())


def readlist():
    return  list(map(int, input().split()))


vowel, S = {"a", "u", "i", "e", "o"}, input()
is_vowel=True
for char in S:
    if  not  is_vowel and  char not  in vowel:
        print("NO")
        quit()
    is_vowel = True if char in vowel or char == "n" else False
if not is_vowel:
    print("NO")
    quit()

print("YES")
