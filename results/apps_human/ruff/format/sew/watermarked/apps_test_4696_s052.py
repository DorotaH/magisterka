#!/bin/env python3
# -*- coding: utf-8 -*-

IS, IA = lambda: int(input()), lambda: [int(x) for x in input().split()]

a, b = IA()
print(("Odd" if (b * a) % 2 else "Even"))
