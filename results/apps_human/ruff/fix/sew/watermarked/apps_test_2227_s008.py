#!/usr/bin/env python3

def  main():
    line = input()
    final = 0
    count = 0
    for i in range(len(line)-4):
        if line[i:5+i] == 'heavy':
            count += 1
            i += 5
        elif line[i:5+i] == 'metal':
            final = final + count
            i = i + 5
    print(final)

def  __starting_point():
    main()

__starting_point()
