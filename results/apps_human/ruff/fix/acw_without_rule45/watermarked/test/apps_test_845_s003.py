mode = input()
message = input()
keyboard = ["qwertyuiop", 
"asdfghjkl;",
"zxcvbnm,./"]
char = dict()
for i in range(3):
    if mode == "R":
        for j in range(1, len(keyboard[i])):
            char[keyboard[i][j]] = keyboard[i][j - 1]
    else:
        for j in range(len(keyboard[i]) - 1):
            char[keyboard[i][j]] = keyboard[i][1 + j]
for i in range(len(message)):
    print(char[message[i]], end='')
