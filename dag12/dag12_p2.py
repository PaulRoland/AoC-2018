# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time

def plant_score(hasplant):
    score=0
    for keys in hasplant:
        score+=keys
    return score

start_time = time.time_ns()

plant_changes=dict()
hasplant=set()

f = open("input.txt", "r")
state=f.readline()[15:].replace('\n','')
for n,s in enumerate(state):
    if s=='#':
        hasplant.add(n)
f.readline()

for i,line in enumerate(f):
    line=line.replace('\n','')
    [check,res]=line.split(' => ')
    if res=='#':
        plant_changes[check]=res

f.close()
n1=500
for gen in range(0,n1):


    new_gen=list()
    for n in hasplant:
        for off in range(0,5):
            
            substring=''
            for i in range(-2,3):
                if n-2+i+off in hasplant:
                    substring+='#'
                    continue
                substring+='.'
            
                
            if substring in plant_changes:
                new_gen.append(n-2+off)

    new_gen.sort()
    hasplant=set(new_gen)
    
    if gen==19:
        p1=plant_score(hasplant)
n2= 50000000000
p2=plant_score(hasplant)


        

print("Part 1",p1)
print("Part 2",int(p2//100*100*n2/n1+p2%100))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))