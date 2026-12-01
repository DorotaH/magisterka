#! /usr/bin/env python
# -*- coding: utf-8 -*-
# vim:fenc=utf-8
#
# Copyright © 2016 missingdays <missingdays@missingdays>
#
# Distributed under terms of the MIT license.

""" """


def read_list():
    return [int(i) for i in input().split()]


def new_list(n):
    return [0 for i in range(0, n)]


def new_matrix(n, m=0):
    return [[0 for i in range(0, m)] for i in range(0, n)]


d, l, v1, v2 = read_list()

t = l / (v1 + v2)

t -= d / (v1 + v2)

print(t)
