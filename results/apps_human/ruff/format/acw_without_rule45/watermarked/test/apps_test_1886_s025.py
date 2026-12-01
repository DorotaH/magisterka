import sys
import math


def wordcap():
    # Takes input
    datain = input()

    # Prints capital
    print(datain[1:] + datain[0].upper())


wordcap()
