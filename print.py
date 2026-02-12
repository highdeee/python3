#!/usr/bin/python3
value =int(input("enter a number to get it binary numbe"))
binary_number = ''
if value > 0:
  if value >= 512:
     binary_number +='1'
     value -=512
  else:
    binary_number += '0'
  if value >= 256:
     binary_number += '1'
     value -= 256
  else:
     binary_number += '0'
  if value >= 128:
     binary_number += '1'
     value -= 128
  else:
     binary_number += '0'
  if value >= 64:
     binary_number += '1'
     value -= 64
  else:
    binary_number += '0'
  if value >= 32:
    binary_number += '1'
    value -= 32
  else:
    binary_number += '0'
  if value >= 16:
     binary_number += '1'
     value -= 16
  else:
    binary_number += '0'
  if value >= 8:
     binary_number += '1'
     value -= 8
  else:
     binary_number += '0'
  if value >= 4:
     binary_number += '1'
     value -= 4
  else:
    binary_number += '0'
  if value >= 2:
     binary_number += '1'
     value -= 2
  else:
     binary_number += '0'
  if value >= 1:
     binary_number += '1'
     value -= 1
  else:
     binary_number += '0'
else:
   print("value less than 0")
print(binary_number)
print(293%256
        )





