#!/usr/bin/env python3
import shutil

# This line of code will display total space, use space, 
du = shutil.disk_usage("/")
print("\ndisk usage : ",du)

# This code will display only free space
freespace = du.free/du.total*100
print("\nDisk free space is : ",freespace)

# The below code will display the cpu usage
import psutil

CPU_usage = psutil.cpu_percent(0.1)
print("\nCPU Usage in 0.1 percent : ", CPU_usage)

CPU_usage = psutil.cpu_percent(0.5)
print("\nCPU Usage in 0.5 percent : ", CPU_usage)

CPU_usage = psutil.cpu_percent(1)
print("\nCPU Usage in 1 percent : ", CPU_usage)
