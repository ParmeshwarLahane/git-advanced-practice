#!/usr/bin/env python3

with open("spider.txt", 'r') as file:
    lines = file.readlines()

with open("spider.txt", 'w') as file:
    for line in linnes:
        if line :        # Remove spacifice contraining "show"
            file.write(line)
