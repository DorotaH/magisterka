vowel = ["a", "e", "i", "o", "u"]
st = input()
num = 0
same_let = 0
last_let = ""
for ch in st:
    if ch in vowel:
        num = 0
        same_let = 0
        let = ""
    else:
        num += 1
        if ch == last_let or last_let == "":  # same not vowel
            last_let = ch
            same_let += 1
        else:
            last_let = ch
            same_let = 1
        if 3 <= num and 3 > same_let:
            print(" ", end="")
            num = 1
            same_let = 1
            last_let = ch
    print(ch, end="")
