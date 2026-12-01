#!/usr/bin/env python3
# -*- coding: utf-8 -*-


n, l = int(input()), list(map(int, input().split()))
if not max(l) > 25:
    print(0)
else:
    print(max(l) - 25)
