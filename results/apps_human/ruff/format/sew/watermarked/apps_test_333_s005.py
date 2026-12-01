from sys import stdin, stdout

f, s = stdin.readline().strip(), stdin.readline().strip()

if not f == s:
    stdout.write(str(max(len(s), len(f))))
else:
    stdout.write("-1")
