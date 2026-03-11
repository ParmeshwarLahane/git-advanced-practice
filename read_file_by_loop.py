#!/usr/bin/env python3

# sepreate file of code ---- Part - 1
with open("spider.txt") as file:
    for line in file:
        print(line.upper())
print("------------End------------")


# Sepreate file of code ---- Part - 2
with open("spider.txt") as file:
    for line in file:
        print(line.strip().upper())
print("------------End------------")


# Sepreate file of code ---- Part - 3
file = open("spider.txt")
lines = file.readlines()
file.close()
lines.sort()
print(lines)


