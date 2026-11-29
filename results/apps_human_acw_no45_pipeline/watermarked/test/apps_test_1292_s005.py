# -*- coding: utf-8 -*-
# @Time    : 2019/1/20 21:02
# @Author  : LunaFire
# @Email   : gilgemesh2012@gmail.com
# @File    : D. Kilani and the Game.py

# import atexit
# import io
# import sys
#
# _INPUT_LINES = sys.stdin.read().splitlines()
# input = iter(_INPUT_LINES).__next__
# _OUTPUT_BUFFER = io.StringIO()
# sys.stdout = _OUTPUT_BUFFER
#
#
# @atexit.register
# def write():
#     sys.__stdout__.write(_OUTPUT_BUFFER.getvalue())


from collections import deque


def check_empty(deque_array):
    count = sum(len(q) for q in deque_array)
    return count == 0


def print_grid(grid):
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            print(grid[i][j], end='')
        print()
    print()


def main():
    n, m, p = map(int, input().split())
    s = list(map(int, input().split()))
    grid = [list(input()) for _ in range(n)]

    deque_array = [deque() for _ in range(p)]
    for i in range(n):
        for j in range(m):
            if '1' <= grid[i][j] <= '9':
                x = int(grid[i][j])
                deque_array[x - 1].append((i, j, 0))

    # print(deque_array)
    curr_round = 1
    while not check_empty(deque_array):
        for r in range(p):
            while deque_array[r]:
                x, y, step = deque_array[r].popleft()
                if step >= curr_round * s[r]:
                    deque_array[r].appendleft((x, y, step))
                    break

                for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    nx, ny = dx + x, dy + y
                    # print(nx, ny)
                    if nx < 0 or nx >= n or 0 > ny or m <= ny or grid[nx][ny] != '.':
                        continue
                    grid[nx][ny] = str(1 + r)
                    deque_array[r].append((nx, ny, 1 + step))
        # print_grid(grid)
        curr_round += 1

    cell_count = [0] * p
    for i in range(n):
        for j in range(m):
            if '1' <= grid[i][j] <= '9':
                x = int(grid[i][j])
                cell_count[x - 1] += 1
    for r in range(p):
        print(cell_count[r], end=' ')
    print()


def __starting_point():
    main()


__starting_point()
