#!/usr/bin/env python3
with open("spider.txt", 'r') as file:
    lines = file.readlines()

with open("spider.txt", 'w') as file:
    for i, line in enumerate(lines, start=1):
        if i != 3: 	# skip line 3
            file.write(line)
