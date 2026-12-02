# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

def comparestring(strings):
    for s1 in strings:
        for s2 in strings:
            if stringmatch(s1,s2)==1:
                return s1,s2

def stringmatch(s1,s2):
    differences=0
    for a,b in zip(s1,s2):
        if a==b:
            continue
        differences+=1
    differences+=abs(len(s2)-len(s1))
    return differences

f = open("input.txt", "r")
total2=0
total3=0
IDs=list()
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    charset=set(list(line))
    IDs.append(line)
    if len(charset)==len(line):
        continue

    plus3=0
    plus2=0
    for s in charset:
        if line.count(s)==2:
            plus2=1
        elif line.count(s)==3:
            plus3=1
        if plus2==1 and plus3==1:
            break
            
    total2+=plus2
    total3+=plus3
                
f.close()

[s1,s2]=comparestring(IDs)
total_p2=''
for a,b in zip(s1,s2):
    if a==b:
        total_p2+=a

print("Part 1",total2*total3)
print("Part 2",total_p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))