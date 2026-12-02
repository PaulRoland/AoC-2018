# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

def draw_terrain(trees,lumbers,max_r,max_c):
    print(' ')
    for r in range(0,max_r+1):
        string=''
        for c in range(0,max_c+1):
            key=rc_key(r,c)
            if key in trees:
                string+='|'
            elif key in lumbers:
                string+='#'
            else:
                string+='.'
        print(string)
        

def rc_key(r,c):
    return str(r)+','+str(c)

def rc_val(key):
    return [int(d) for d in key.split(',')]

f = open("input.txt", "r")
trees=set() #     '|' in input
lumbers=set() #   '#' in input
#opens=set() #     '.' in input


for row,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    for col,s in enumerate(line):
        if s=='|':
            trees.add(str(row)+','+str(col))
        if s=='#':
            lumbers.add(str(row)+','+str(col))
    print(line)
f.close()

max_r=row
max_c=col
counter=0
#dirs=[[-1,0],[0,1],[1,0],[0,-1]]
dirs=[[-1,0],[-1,1],[0,1],[1,1],[1,0],[1,-1],[0,-1],[-1,-1]]


#Find a loop in the resource values
resource_values=list()
prev_val=0

while True:
    new_trees=set()
    new_lumb=set()
    open_fields=dict()
    
    for tree in trees:
        r,c=rc_val(tree)
        nbrs_lumb=0
        for [dr,dc] in dirs:
            if r+dr>max_r or c+dc>max_c or r+dr<0 or c+dc<0:
                continue
        
            loc=rc_key(r+dr,c+dc)
            if loc in lumbers:
                nbrs_lumb+=1
                continue
            if loc in trees:
                continue
            
            if loc in open_fields:
                open_fields[loc]+=1
            else:
                open_fields[loc]=1
        
        if nbrs_lumb>=3:
            new_lumb.add(tree)
        else:
            new_trees.add(tree)
    
    for lumb in lumbers:
        r,c=rc_val(lumb)
        nbrs_lumb=0
        nbrs_trees=0
        for [dr,dc] in dirs:
            if r+dr>max_r or c+dc>max_c or r+dr<0 or c+dc<0:
                continue

            loc=rc_key(r+dr,c+dc)
            if loc in lumbers:
                nbrs_lumb+=1
            elif loc in trees:
                nbrs_trees+=1
        
        if nbrs_lumb>=1 and nbrs_trees>=1:
            new_lumb.add(lumb)
    
    #Open fields is a dictionary, made/counted by neighbouring trees
    for field in open_fields:
        if open_fields[field]>=3:
            #print("added tree",field)
            new_trees.add(field)
      
    #Replace trees and lumbers
    trees=set(new_trees)
    lumbers=set(new_lumb)

    
    #Find loop in resource values
    res_val=len(trees)*len(lumbers)
    if res_val in resource_values:
        index = resource_values.index(res_val)
        if resource_values[index-1]==prev_val:
            #loop detected
            loop_length=counter-index
            loop_offset=counter-loop_length
            #stop upper while loop
            break
    
    prev_val=res_val
    resource_values.append(res_val)
    counter+=1
    #if counter>=495:
    #    draw_terrain(trees, lumbers, max_r, max_c)
            
print("Part 1",resource_values[10-1])
print("Part 2",resource_values[1000000000%loop_length+loop_offset])
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))