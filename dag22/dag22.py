# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
import numpy as np
from collections import deque
start_time = time.time_ns()

f = open("input.txt", "r")

depth=3198
x_tar=12
y_tar=757


#depth=510
#x_tar=10
#y_tar=10
n =4
geo=np.zeros((n*y_tar,n*x_tar))
ero=np.zeros((n*y_tar,n*x_tar))
typ=np.zeros((n*y_tar,n*x_tar),np.int8)

for y in range(0,n*y_tar):
    for x in range(0,n*x_tar):
        if x==0 and y==0: 
            geo[y,x]=0
        elif x==x_tar and y==y_tar:
            geo[y,x]=0            
        elif x==0:
            geo[y,x]=y*48271
        elif y==0:
            geo[y,x]=x*16807
        else:
            geo[y,x]=ero[y-1,x]*ero[y,x-1]
            
        ero[y,x]=(geo[y,x]+depth)%20183
        typ[y,x]=ero[y,x]%3
print("Part 1",np.sum(typ[0:y_tar+1,0:x_tar+1]))





#rocky: needs climbing gear or the torch
#wet: needs clmbing gear or nothing
#narrow: torh or nothing 

#start with torch equiped
#changing costs 7 minutes
#finish with the torch equiped
#You can move to an adjacent region (up, down, left, or right; never diagonally) 
#if your currently equipped tool allows you to enter that region. 
#Moving to an adjacent region takes one minute. 
#(For example, if you have the torch equipped, you can move between rocky and narrow regions, 
# but cannot enter wet regions.)

#You can change your currently equipped tool or put both away 
#if your new equipment would be valid for your current region. 
#Switching to using the climbing gear, torch, or neither always 
#takes seven minutes, regardless of which tools you start with. 
#(For example, if you are in a rocky region, you can switch from 
# the torch to the climbing gear, but you cannot switch to neither.)

#tools=['torch','climbing_gear','nothing']
ground_tools=[[0,1],[1,2],[0,2]]
dirs=[[1,0],[0,1],[-1,0],[0,-1]]
#houd een minimum bij voor elk type tool
min_map=np.ones((3,n*y_tar,n*x_tar))*9999999
min_map[0,y_tar,x_tar]=1300
min_map[0,0,0]=0

#sx,sy,tool,time
stack = deque([[0,0,0,0]])

while stack:
    [sx,sy,tool,steps]=stack.popleft()
    
    #Stop als het te lang duurt
    if steps+abs(y_tar-sy)+abs(x_tar-sx)>min_map[0,y_tar,x_tar]: continue

    #Ontdek nieuwe plekken
    for dx,dy in dirs:
        #Buiten het gebied, stoppen
        if sx+dx<0 or sx+dx>=n*x_tar or sy+dy<0 or sy+dy>=n*y_tar: continue
        
        #Controleer of huidige tool geschikt is voor nieuwe vakje
        if tool not in ground_tools[typ[sy+dy,sx+dx]]: continue
    
        if steps+1<min_map[tool,sy+dy,sx+dx]:
            min_map[tool,sy+dy,sx+dx]=steps+1
            stack.append([sx+dx,sy+dy,tool,steps+1])
            
    #Tool wissels
    for tool_option in ground_tools[typ[sy,sx]]:
        if tool_option == tool:
            continue #niet een vertakking maken voor de huidige tool
        
        if min_map[tool_option,sy,sx]>steps+7:
            min_map[tool_option,sy,sx]=steps+7
            stack.append([sx,sy,tool_option,steps+7])

print("Part 2",min_map[0,y_tar,x_tar])
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))
