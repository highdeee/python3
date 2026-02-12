#!/usr/bin/python3
number = int(input("enter a number"))
max_number = number
count = 0
min_number = 2
print(min_number, end = ' ')
while min_number <= max_number:

    divider = 2
    if min_number % divider == 0:
        count +=1
    else:
            print(min_number, end=' ')
    min_number +=1
print()
print(count)
