# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
import re
import matplotlib.pyplot as plt
start_time = time.time_ns()

data=list()

def keygen(x,y):
    return str(y)+'_'+str(x)

def plot_well(sand):
    #1=sand, #2=stillwater #3=movingwater
    plt.figure(figsize=[12,12])
    for s in sand:
        [y,x]=[int(d) for d in s.split('_')]
        if sand[s]==2:
            plt.plot(x,-y,'b.')
        if sand[s]==3:
            plt.plot(x,-y,'k.')
    for s in sand:
        [y,x]=[int(d) for d in s.split('_')]
        if sand[s]==1:
            plt.plot(x,-y,'r.')
    plt.show()


sand = dict()
f = open("input.txt", "r")
max_y=0
min_y=10000
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('\n','')
    nums=[int(d) for d in re.findall(r'\d+',line)]
    l1=line.split('=')[0]
    for i in range(nums[1],nums[2]+1):
        if l1=='x':
            key=str(i)+'_'+str(nums[0])
            max_y=max(max_y,i)
            min_y=min(min_y,i)
        else:
            key=str(nums[0])+'_'+str(i)
            max_y=max(max_y,nums[0])
            min_y=min(min_y,nums[0])
        sand[key]=1
f.close()

#plot_well(sand)
well_stack=[[500,0]]

while well_stack:
    [wx,wy]=well_stack.pop()
    while True:
        
        #stop als we voorbij het laagste punt zijn
        if wy>max_y:
            break       
        
        #Huidige beginpunt zit inmiddels in stabiel water
        key_c=keygen(wx,wy)
        if key_c in sand:
            if sand[key_c]==2:
                #print("Dit punt zit inmiddels in stabiel water",wy,wx)
                break
            

        key_d=keygen(wx,wy+1)
        if key_d not in sand:
            sand[key_c]=3
            wy+=1
            continue
        
        if sand[key_d]==3:
            sand[key_c]=3
            wy+=1
            continue
        
        if sand[key_d]==1 or sand[key_d]==2:
            #We zijn op zand of stilstaand water geland
            off_l,off_r=[0,0]
            still_left=False
            still_right=False
            
            
            #Crawl to left
            while True:
                key_dl=keygen(wx+off_l,wy+1)
                if key_dl not in sand:
                    well_stack.append([wx+off_l,wy])
                    #print("Well generated, L")
                    break
                if sand[key_dl]==3:
                    #Well was already generated
                    break
                
                #Check if there is a wall to the left
                key_l=keygen(wx+off_l-1,wy)
                if key_l in sand:
                    if sand[key_l]==1:
                        still_left=True
                        break
                off_l-=1
                
            #Crawl to right
            while True:
                key_dr=keygen(wx+off_r,wy+1)
                if key_dr not in sand:
                    well_stack.append([wx+off_r,wy])
                    #print("Well generated, R")
                    break
                if sand[key_dr]==3:
                    #Well was already generated
                    break
                
                #Check if there is a wall to the right
                key_r=keygen(wx+off_r+1,wy)
                if key_r in sand:
                    if sand[key_r]==1:
                        still_right=True
                        break
                off_r+=1

        if still_left==True and still_right==True:
            #print("Still water gevonden", wy,wx+off_l,wx+off_r)
            for i in range(wx+off_l,wx+off_r+1):
                sand[keygen(i,wy)]=2
            wy-=1 #Kijk weer een niveau hoger terug want deze is netjes gevuld
            
        else:
            #print("Stromende lijn gevonden", wy,wx+off_l,wx+off_r,still_left,still_right)
            for i in range(wx+off_l,wx+off_r+1):
                sand[keygen(i,wy)]=3
            break


total_p1=0
total_p2=0
for key in sand:
    if int(key.split('_')[0])<min_y:
        continue
    if sand[key]==1:
        continue
    total_p1+=1
    if sand[key]==2:
        total_p2+=1
print("Part 1",total_p1)
print("Part 2",total_p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))
plot_well(sand)