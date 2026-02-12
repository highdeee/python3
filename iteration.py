#!/usr/bin/python3
product = ''
number = int(input())
for row in range(number + 1):
    for column in range(number +1):
        product = row*column
        print('{0:4}'.format(product), end='')
    print()

