#
#    ------------------------------------------------
#           ____          _     Generatered using
#          / ___|        | |
#         | |    __ _  __| | ___ _ __  ______ _
#         | |   / _` |/ _` |/ _ \ '_ \|_  / _` |
#         | |__| (_| | (_| |  __/ | | |/ / (_| |
#          \____\____|\____|\___|_| |_/___\____|
#
#      GNU Affero General Public License v3.0
#    ------------------------------------------------
#    Author   : prophet
#    Created  : 2020-07-24 11:19:20.229238
#    UUID     : dFs0Ek0q78tkOXbf
#    ------------------------------------------------
#
production = True

import sys, math, collections


def input(input_format=0, multi=0):

    if multi > 0:
        return [input(input_format) for i in range(multi)]
    else:
        next_line = sys.stdin.readline()[0:-1]

        if input_format >= 10:
            use_list = False
            input_format = int(str(input_format)[-1])
        else:
            use_list = True

        if input_format == 0:
            formatted_input = [next_line]
        elif 1 == input_format:
            formatted_input = list(map(int, next_line.split()))
        elif 2 == input_format:
            formatted_input = list(map(float, next_line.split()))
        elif 3 == input_format:
            formatted_input = list(next_line)
        elif 4 == input_format:
            formatted_input = list(map(int, list(next_line)))
        elif 5 == input_format:
            formatted_input = next_line.split()
        else:
            formatted_input = [next_line]

        return formatted_input if use_list else formatted_input[0]


def out(output_line, output_format=0, newline=True):

    formatted_output = ""

    if 0 == output_format:
        formatted_output = str(output_line)
    elif 1 == output_format:
        formatted_output = " ".join(map(str, output_line))
    elif 2 == output_format:
        formatted_output = "\n".join(map(str, output_line))
    elif 3 == output_format:
        formatted_output = "".join(map(str, output_line))

    print(formatted_output, end="\n" if newline else "")


def log(*args):
    if not production:
        print("$$$", end="")
        print(*args)


enu = enumerate
ter, ceil = lambda a, b, c: b if a else c, lambda a, b: -(-a // b)
flip = lambda a: (a + 1) & 1


def mapl(iterable, format=0):

    if 0 == format:
        return list(map(int, iterable))
    elif 1 == format:
        return list(map(str, iterable))
    elif 2 == format:
        return list(map(list, iterable))


#
#   >>>>>>>>>>>>>>> START OF SOLUTION <<<<<<<<<<<<<<
#


def solve():

    n, k, l = input(1)
    d = input(1)

    log(k, l)
    log(d)

    f = [l - i for i in d]

    log(f)

    p = [(0, (2 * k) - 1)]

    for i in f:
        a, b = p[-1]
        if i >= k:
            p.append((0, 2 * k - 1))
        else:
            fb = k + i
            fa = max(a + 1, k - i)
            log(i, fb, fa)
            if fb < fa:
                out("No")
                return

            p.append((fa, fb))
        log(p)
    else:
        out("Yes")

    log("")
    return


for i in range(0, input(11)):
    solve()

#
#   >>>>>>>>>>>>>>>> END OF SOLUTION <<<<<<<<<<<<<<<
#
