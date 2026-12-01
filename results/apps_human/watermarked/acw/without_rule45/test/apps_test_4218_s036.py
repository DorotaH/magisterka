a = int(input())
b = sum(bool(i % 2 != 0)
    for i in range(1, a + 1))
sub = b / a

print(sub)
