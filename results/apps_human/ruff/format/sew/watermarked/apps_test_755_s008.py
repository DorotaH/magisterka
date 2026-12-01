#! /usr/bin/env python
# -*- coding: utf-8 -*-
# vim:fenc=utf-8
#
# Copyright © 2016 missingdays <missingdays@missingdays>
#
# Distributed under terms of the MIT license.

""" """

a = int(input())

b = a // 5

c = a % 5

if not c > 0:
    print(b)
else:
    print(b + 1)
