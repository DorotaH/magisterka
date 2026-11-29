# python3
from  operator import  eq


def  is_palindrome(string):
    half = 1 + len(string) // 2
    return all(map(eq, string[:half], reversed(string)))


def  main():
    string = input()
    first = string[0]

    if not all(symbol == first for symbol in string):
        print(len(string) - 1 if is_palindrome(string) else len(string))
    else:
        print(0)


main()
