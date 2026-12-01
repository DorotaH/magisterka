
from sys import stdin, stdout


def write(x):
    stdout.write("\n" + str(x))


inp = stdin.readline().strip("\n")
write(int(inp[-1]) % 2)

