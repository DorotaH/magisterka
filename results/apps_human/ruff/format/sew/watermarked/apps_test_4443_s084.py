c = input()
chr = "abcdefghijklmnopqrstuvwxyz"
for i in range(len(chr)):
    if chr[i] == c:
        print(chr[1 + i])
