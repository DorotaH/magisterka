def main():
    keys = "qwertyuiopasdfghjkl;zxcvbnm,./"
    direction = input()
    message = input()
    offset = 1 if direction == "L" else -1
    for letter in message:
        print(keys[offset + keys.index(letter)], end="")


main()
