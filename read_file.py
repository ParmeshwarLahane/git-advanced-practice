#!/usr/bin/env python3

file = open("spider.txt")	# this line open file as read mode
print(file.readline())		# this line first line of spider.txt
print(file.readline())		# this line of code display second line of txt file
print(file.read())		# this line of code display remaing all fine of txt file
file.close()		# This line will close the file

print("\n-----------------------------------------------------------------------------------------------\n")

with open("spider.txt") as file:
    print(file.readline())
