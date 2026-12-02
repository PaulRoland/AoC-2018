# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

def get_const(star,constellations):
    in_constallations=list()
    for n,const in enumerate(constellations):
        for stars in const:
            if abs(star[0]-stars[0])+abs(star[1]-stars[1])+abs(star[2]-stars[2])+abs(star[3]-stars[3])<=3:
                in_constallations.append(n)
                break
    return in_constallations

f = open("input.txt", "r")
data=list()
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    [a,b,c,d]=[int(d) for d in line.split(',')]
    data.append([a,b,c,d])
f.close()

constellations=list()
for star in data:
    const=get_const(star,constellations)
    if len(const)==0:
        constellations.append([star])

    elif len(const)==1:
        constellations[const[0]].append(star)
    else:
        total=[star]
        for n in const:
            total.extend(constellations[n])
        for n in const[::-1]:
            constellations.pop(n)
        constellations.append(total)
            
    
        
    
    

print("Part 1")
print("Part 2")
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))