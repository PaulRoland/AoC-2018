# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()
total=0
freqs=set()
total_p2=0
total_p1=0
while True:
    f = open("input.txt", "r")
    for i,line in enumerate(f):
        line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
        total+=int(line)
        if total in freqs:
            print(total)
            total_p2=total
            break
        freqs.add(total)
    if total_p1==0:
        total_p1=total
    
    f.close()
    if total_p2>0:
        break



print("Part 1",total_p1)
print("Part 2",total_p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))