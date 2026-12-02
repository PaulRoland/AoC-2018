# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()


def n_in_range(tx,ty,tz):
    bots_in_range=0
    for bot_key in bots:
        [x,y,z,r]=bots[bot_key]
        dist=abs(tx-x)+abs(ty-y)+abs(tz-z)
        if dist<=r:
            bots_in_range+=1
    return bots_in_range

f = open("input.txt", "r")
bots=dict()
max_bot_r=0

r_lim=[99999999,0]
x_lim=[0,0]
y_lim=[0,0]
z_lim=[0,0]

for i,line in enumerate(f):
    line=line.replace('pos=<','').replace('>','').replace(' r=','').replace('\n','')
    [x,y,z,r]=[int(d) for d in line.split(',')]
    key=str(x)+','+str(y)+','+str(z)
    bots[key]=[x,y,z,r]
    
    r_lim=[min(r,r_lim[0]),max(r,r_lim[1])]
    x_lim=[min(x,x_lim[0]),max(x,x_lim[1])]
    y_lim=[min(y,y_lim[0]),max(y,y_lim[1])]
    z_lim=[min(z,z_lim[0]),max(z,z_lim[1])]

    if r>max_bot_r:
        max_bot_r=r
        max_bot=key
f.close()

[tx,ty,tz,tr]=bots[max_bot]
bots_in_range=0
for bot_key in bots:
    [x,y,z,r]=bots[bot_key]
    dist=abs(tx-x)+abs(ty-y)+abs(tz-z)
    if dist<=tr:
        bots_in_range+=1


#Try finding optimum location by using multiple refinements
stepsize=r_lim[0]*2
while stepsize>=1:
    max_score=0
    best_loc=[0,0,0]
    for x in range(x_lim[0],x_lim[1]+stepsize,stepsize):
        for y in range(y_lim[0],y_lim[1]+stepsize,stepsize):
            for z in range(z_lim[0],z_lim[1]+stepsize,stepsize):
                score=n_in_range(x,y,z)
                if score>max_score:
                    max_score=score
                    best_loc=[x,y,z]
    x_lim=[best_loc[0]-stepsize,best_loc[0]+stepsize]
    y_lim=[best_loc[1]-stepsize,best_loc[1]+stepsize]
    z_lim=[best_loc[2]-stepsize,best_loc[2]+stepsize]
    stepsize=stepsize//2
print("Part 1",bots_in_range)
print("Part 2",sum(best_loc))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))