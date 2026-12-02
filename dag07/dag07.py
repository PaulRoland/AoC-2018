# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

def process_dependencies_order(dependencies):
    done=set()
    volgorde=''
    opties=list()
    keys_to_go=list(dependencies.keys())
    
    while True:
        for key in keys_to_go:
            if dependencies[key]<=done:
                opties.append(key)
                keys_to_go.remove(key)
        
        #sorteer de opties en ga aan de slag met de alfabetisch eerstvolgende
        opties.sort()
        volgende=opties.pop(0)
        volgorde+=volgende
        done.add(volgende)
            
            
        if len(done)==len(list(dependencies.keys())):
            break
        
    return volgorde

def process_dependencies(workers,base_cost,dependencies):
    t=0
    done=set() #Bijhouden in een set zodat we deelverzamelingen kunnen vergelijken
    working_on=dict()
    options_cost=dict()
    options_list=[]
    keys_to_go=list(dependencies.keys()) #Zet alle opties in een lijst, hier verdwijnen steeds opties uit vervolgens
    
    for i in range(workers):
        working_on[i]=[]


    while True:
        
        #Update the letters being worked on
        in_process=[]
        for worker in working_on:
            if len(working_on[worker])<1:
                continue
    
            if working_on[worker][1]>1:
                working_on[worker][1]-=1
                in_process.append(working_on[worker][0])
                
            elif working_on[worker][1]==1:
                #print("Op",t,"Done working on",working_on[worker][0])
                done.add(working_on[worker][0])
                working_on[worker]=[]
                
        #Maak een lijst van nieuwe opties om aan te werken
        for opt in keys_to_go:
            if dependencies[opt]<=done:
                #('options',opt,'cost',base_cost+ord(opt)-64)
                options_cost[opt]=base_cost+ord(opt)-64
                options_list.append(opt)
                keys_to_go.remove(opt)
                #print(options_cost)
        
        options_list.sort()
        #Assign workers
        for worker in working_on:
            
            #Zijn er nog klusjes te verdelen?
            if len(options_list)==0:
                #print("Op",t,"geen nieuwe klussen beschikbaar")
                break
            #Kijk of een worker niets aan het doen is!
            if len(working_on[worker])<1:
                nieuwe_klus=options_list.pop(0)
                #print(options_list)
                working_on[worker]=[nieuwe_klus,options_cost[nieuwe_klus]]
                #print("Op",t,"krijgt worker",worker,"klusje",nieuwe_klus)

        working_on_string=''
        for worker in working_on:
            if len(working_on[worker])<1:
                working_on_string+='. '
                continue
            working_on_string+=working_on[worker][0]
            working_on_string+=' '
            
        #print(10000+t,working_on_string,''.join(list(done)))

        if len(done)==len(list(dependencies.keys())):
            break
        t+=1
    return t
    

f = open("input.txt", "r")
depen=dict()
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    l1,l2=line[5],line[36]
    if l2 in depen:
        depen[l2].add(l1)
    else:
        depen[l2]={l1}
    
    if l1 not in depen:
        depen[l1]=set()
    
f.close()

print("Part 1",process_dependencies_order(depen))
print("Part 2",process_dependencies(5,60,depen))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))