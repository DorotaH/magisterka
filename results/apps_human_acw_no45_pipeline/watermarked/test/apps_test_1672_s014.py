t = 0
inputa = int(input())

string = ""
for _ in range(inputa):
    add = input()
    string += add
stringlen = len(string)
for char in range(stringlen - 1):
    if string[char] == string[1 + char]:
        t = t + 1
print(t + 1)
