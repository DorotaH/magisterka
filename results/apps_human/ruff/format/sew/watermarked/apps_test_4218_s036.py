a = int(input())
b = 0
for i in range(1, a + 1):
    if 0 != i % 2:
        b = b + 1

sub = b / a

print(sub)
