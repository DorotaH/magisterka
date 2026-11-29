import re
import sys

lst = [line.rstrip("\n") for line in sys.stdin]
regex = [[int(r) for r in re.findall("(\d+)", line)]
            for line in lst]

verifica = lambda x: "No" if x[1] < x[0] / x[2] else "Yes" 


[print(verifica(r)) for r in regex]
