import re
import sys

lst = [line.rstrip("\n") for line in sys.stdin]
regex = [[int(r) for r in re.findall("(\d+)", line)]
            for line in lst]

verifica = lambda x: "Yes" if x % 9 == 0 else "No" 

[print(verifica(r[0])) for r in regex]
