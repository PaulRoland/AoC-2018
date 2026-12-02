# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

f = open("input.txt", "r")
beacons=dict()
min_x=100
min_y=100
max_x=100
max_y=100


for i,line in enumerate(f):
    x,y=[int(d) for d in line.split(', ')]
    beacons[i]=[x,y]
    min_x=min(x,min_x)
    min_y=min(y,min_y)
    max_x=max(x,max_x)
    max_y=max(y,max_y)
f.close()

closest=dict()
max_total=10000
region_size=0
for xx in range(min_x-250,max_x+250):
    for yy in range(min_y-250,max_y+250):
        min_dist=10*99
        min_i=0
        note=True
        total=0
        for i in beacons:
            distance=abs(xx-beacons[i][0])+abs(yy-beacons[i][1])
            total+=distance
            
            if distance<min_dist:
                min_dist=distance
                min_i=i
                
        if total<max_total:
            region_size+=1
            
            
        min_count=0
        for i in beacons:
            distance=abs(xx-beacons[i][0])+abs(yy-beacons[i][1])
            if distance==min_dist:
                min_count+=1
        
        if min_count==1:
            if min_i in closest:
                closest[min_i]+=1
            else:
                closest[min_i]=1
        


print("Part 1")
print("Part 2",region_size)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))