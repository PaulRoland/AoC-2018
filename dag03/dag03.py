# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
import numpy as np
import re
start_time = time.time_ns()

f = open("input.txt", "r")
inp=list()

plots=np.zeros((1000,1000))
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    ID,c,r,w,h=[int(d) for d in re.findall('\d+',line)]
    print(line)
    inp.append(line)
    plots[r:r+h,c:c+w]+=1500+ID
        
f.close()

total_p1=np.sum(plots>2909)

#Find which ID is unaltered
for line in inp:
   ID,c,r,w,h=[int(d) for d in re.findall('\d+',line)]
   if set(plots[r:r+h,c:c+w].flatten()) == {1500.0+ID}:
       total_p2=ID
       break



print("Part 1",total_p1)
print("Part 2",total_p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))