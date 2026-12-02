# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""
def map_tree(i,instr):
    meta_sum=0
    n_child_nodes=instr[i]
    n_meta=instr[i+1]
    i+=2
    
    while n_child_nodes>0:
        i,new_meta_sum = map_tree(i,instr)
        meta_sum+=new_meta_sum
        n_child_nodes-=1
    
    while n_meta>0:
        meta_sum+=instr[i]
        i+=1
        n_meta-=1
    return i,meta_sum

def map_tree2(i,instr):
    n_child_nodes=instr[i]
    n_childs=instr[i]
    n_meta=instr[i+1]
    i+=2
    
    childs=list()
    while n_child_nodes>0:
        i,new_meta_sum = map_tree2(i,instr)
        childs.append(new_meta_sum)
        n_child_nodes-=1
        
    meta_sum=0
    if n_childs==0:
        #Sum of metas
        while n_meta>0:
            meta_sum+=instr[i]
            i+=1
            n_meta-=1
    else:
        while n_meta>0:
            child_number=instr[i]
            i+=1
            n_meta-=1
            if child_number==0:
                continue
            if child_number>len(childs):
                continue
            
            meta_sum+=childs[child_number-1]

    return i,meta_sum    


import time
start_time = time.time_ns()

f = open("input.txt", "r")
instr=[int(d) for d in f.readline().split(' ')]
f.close()

i,p1=map_tree(0,instr)
i,p2=map_tree2(0,instr)

print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))