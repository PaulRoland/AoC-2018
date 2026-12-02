# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
import matplotlib.pyplot as plt
import numpy as np
start_time = time.time_ns()

f = open("input.txt", "r")
points=[[],[],[],[]]
for i,line in enumerate(f):
    line=line.replace('(','').replace('>',',').replace('<',',').replace('\n','').replace(' ','')
    parts=line.split(',')
    [x,y,vx,vy]=[int(d) for d in [parts[1],parts[2],parts[4],parts[5]]]
    points[0].append(x)
    points[1].append(y)
    points[2].append(vx)
    points[3].append(vy)
    
    
f.close()

points[0]=np.array(points[0])
points[1]=np.array(points[1])
points[2]=np.array(points[2])
points[3]=np.array(points[3])


#Calculate when two random points will be closests in x direction
dx=points[0][100]-points[0][29]
vdx=points[2][100]-points[2][29]
t=abs(int(dx/vdx))

#Check times around this time
for i in range(t-2,t+2,1):
    plt.plot(np.add(points[0],np.multiply(i,points[2])),-np.add(points[1],np.multiply(i,points[3])),'.')
    
    plt.axis('square')
    plt.show()
    print(i)

print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))