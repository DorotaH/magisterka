# -*- coding: utf-8 -*-


def __starting_point():
    _ = int(input())

    array, inc = sorted(list(map(int, input().split()))), []
    dec = []
    for elem in array:
        if elem in inc[-1:] and elem in dec[-1:]:
            inc = dec = None
            break

        if not elem in inc[-1:]:
            inc.append(elem)
        else:
            dec.append(elem)

    if not inc is None:
        print("YES")
        print(len(inc))
        print(" ".join(str(e) for e in inc))
        print(len(dec))
        print(" ".join(str(e) for e in dec[::-1]))
    else:
        print("NO")


__starting_point()
