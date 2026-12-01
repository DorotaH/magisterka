__copyright__ = ""
__author__, __email__ = "Son-Huy TRAN", "sonhuytran@gmail.com"
__doc__, __version__ = "", "1.0"


def main() -> int:
    (s, t) = input(), input()
    i = 0

    for instruction in t:
        if instruction == s[i]:
            i = i + 1

    print(1 + i)
    return 0


def __starting_point():
    exit(main())


__starting_point()
