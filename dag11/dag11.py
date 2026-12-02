# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

def power(x,y,gsn):
    total=0
    for yy in range(y,y+3):
        for xx in range(x,x+3):
        
            total +=fuel_cell(xx,yy,gsn)

    return total

def power(x,y,s,gsn):
    total=0
    for yy in range(y,y+s):
        for xx in range(x,x+s):
        
            total +=fuel_cell(xx,yy,gsn)

    return total

def fuel_cell(x,y,gsn):
    rack_id=x+10
    pl=rack_id*y
    pl+=gsn
    pl*=rack_id
    digit=int(str(10000000000000+pl)[-3])
    digit-=5
    #print(x,y,digit)
    return digit


import time
import numpy as np
start_time = time.time_ns()

gsn=7400

maxp=0

grid=[]
for x in range(0,301):
    row=[]
    for y in range(0,301):
        row.append(fuel_cell(x,y,gsn))
    grid.append(row)
grid=np.array(grid)
print(grid)    
        

for s in range(1,15):
    for x in range(1,300-s):
        for y in range(1,300-s):
            tp=np.sum(grid[x:x+s,y:y+s])
            if tp>maxp:
                print(x,y,s,tp)
                maxp=tp


print("Part 1")
print("Part 2")
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))