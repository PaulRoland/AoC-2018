# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()
from collections import deque
f = open("input.txt", "r")
for i,line in enumerate(f):
    line=line.replace('\n','')
    print(line)
    
f.close()

def split_string(path):
    splits=[]
    par_open=0
    for i,n in enumerate(path):
        if n=='(': par_open+=1
        if n==')': par_open-=1
        if n=='|' and par_open==0:
            splits.append(i)
    if len(splits)==0:
        return [path]
    
    options=list()
    last_index=0
    for split_index in splits:
        options.append(path[last_index:split_index])
        last_index=split_index+1
    options.append(path[last_index:])
    return options 

#First parse the regex
maze=line[1:-1]
moves={'N':[-2,0],'E':[0,2],'S':[2,0],'W':[0,-2]}
locations_min_length=dict()
path_stack=deque()

splits = split_string(maze)
for path_option in splits:
    path_stack.appendleft([path_option,0,0,0])

while path_stack:
    path,r,c,steps=path_stack.popleft()

    for i,n in enumerate(path):
        if n in moves:
            steps+=1
            r+=moves[n][0]
            c+=moves[n][1]
            
            key=str(r)+','+str(c)
            if key in locations_min_length:
                locations_min_length[key]=min(steps,locations_min_length[key])
            else:
                locations_min_length[key]=steps
                
        if n=='(':
            key=str(r)+','+str(c)
            if locations_min_length[key]<steps:
                break
            par_open=1
            i_offset=0
            while True:
                i_offset+=1
                if path[i+i_offset]=='(': 
                    par_open+=1
                if path[i+i_offset]==')': 
                    par_open-=1
                    #print(par_open)
                if par_open==0:
                    splits=split_string(path[i+1:i+i_offset])
                    for path_option in splits:
                        path_stack.append([path_option+path[i+i_offset+1:],r,c,steps])
                    break
            break

lengths=list(locations_min_length.values())
p1=max(lengths)
p2=0
for l in lengths:
    if l>=1000:
        p2+=1
            



print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))