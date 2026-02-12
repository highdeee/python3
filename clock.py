#!/usr/bin/python3
import sys
import random 
import time
add = 0
while True:
    x = eval(input())
    if x == 90:
        sys.exit()
    add += x
print(add)
