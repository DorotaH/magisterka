def main():
    s = input()
    print(min(abs(int(s[i : i + 3]) - 753) for i in range(0, len(s) - 3 + 1)))


main()
