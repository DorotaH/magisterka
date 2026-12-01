# -*-coding:utf-8-*-
import sys

input = sys.stdin.readline


def ngram(data, n):
    return [data[i : i + n] for i in range(0, len(data))]


def main():
    s = input().rstrip()
    datas, answers = ngram(s, 3), []

    for data in datas:
        answers.append(abs(753 - int(data)))
    print(min(answers))


def __starting_point():
    main()


__starting_point()
