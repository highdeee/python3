#!/usr/bin/python3
n = 1
MAX = 20
while n <= MAX:
    factor = 1
    while factor <= n:
        if n % factor == 0:
            print(factor, end=' ')
        factor += 1
    print()
    n += 1



