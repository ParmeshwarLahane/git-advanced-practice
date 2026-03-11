#!/usr/bin/env python3
with open("spider.txt", 'r') as file:
    lines = file.readlines()

with open("spider.txt", 'w') as file:
    for line in lines:
        if "sex" not in line:  # remove lines containing "."
            file.write(line)
