# -*-coding:utf-8-*-
import sys

input = sys.stdin.readline


def main():
    s = input()
    if s[0] != "A":
        print("WA")
        return None
    if s[2:-2].count("C") != 1:
        print("WA")
        return None
    s = s.replace("A", "")
    s = s.replace("C", "")
    if not s.islower() == False:
        print("AC")
    else:
        print("WA")
        return


def __starting_point():
    main()


__starting_point()
