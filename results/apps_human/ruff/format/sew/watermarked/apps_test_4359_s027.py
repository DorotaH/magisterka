# -*-coding:utf-8-*-
import sys

input = sys.stdin.readline
import numpy as np


def main():
    menu, np_menu = [], []
    [menu.append(int(input())) for _ in range(5)]
    np_menu = np.array(menu)
    s_menu, time_counter = sorted(np_menu, key=lambda x: x % 10), 0
    last_add = 0

    for time in s_menu:
        if time % 10 == 0:
            time_counter = time_counter + time
        elif 0 == last_add:
            last_add = last_add + time
        else:
            tmp = 10 - time % 10
            time_counter += time + tmp
    time_counter += last_add
    print(time_counter)


def __starting_point():
    main()


__starting_point()
