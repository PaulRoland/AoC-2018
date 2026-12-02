# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
from collections import defaultdict
start_time = time.time_ns()

plant_changes=defaultdict(lambda: '.')
hasplant=defaultdict(lambda: False)


f = open("input.txt", "r")
state=f.readline()[15:].replace('\n','')
for n,s in enumerate(state):
    if s=='#':
        hasplant[n]=True
f.readline()

for i,line in enumerate(f):
    line=line.replace('\n','')
    [check,res]=line.split(' => ')
    plant_changes[check]=res



f.close()

for i in range(0,500):
    next_gen=''
    
    #Boundaries
    next_gen+=plant_changes['....'+state[0]]
    next_gen+=plant_changes['...'+state[0:2]]
    next_gen+=plant_changes['..'+state[0:3]]
    next_gen+=plant_changes['.'+state[0:4]]
    
    #Main part
    for n in range(2,len(state)-2):
        next_gen+=plant_changes[state[n-2:n+3]]
    
    next_gen+=plant_changes[state[-4:]+'.']
    next_gen+=plant_changes[state[-3:]+'..']
    next_gen+=plant_changes[state[-2:]+'...']
    next_gen+=plant_changes[state[-1]+'....']

    state=next_gen

score=0
for n,s in enumerate(state):
    if s=='#':

        score+=(n-(i+1)*2)

print("Part 1",score)
print("Part 2")
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))