#!/usr/bin/python3
number = int(input("enter a number"))
count = 1
while count < number:
    print('x'*count)
    count +=1
count = 1
while number >= count:
        print('x'*number)
        number -=1
print()

