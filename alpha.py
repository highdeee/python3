#!/usr/bin/python3
count = 0
word = str(input("enter a word to get the alphabet: "))
for c in  word:
    if c == 'a' or c == 'A'or c == 'e' or c == 'E' or c == 'I' or c == 'i' or c == 'o' or c == 'O' or c == 'u' or c == 'U':
        count += 1
        print(c)
    elif c == 'X' or c == 'x':
        print("wrong letter")
print(count)
