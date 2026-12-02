# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time

start_time = time.time_ns()

f = open("input.txt", "r")
corners=dict()
carts=dict()

def rckey(r,c):
    return str(r).zfill(3)+'_'+str(c).zfill(3)

def keyrc(key):
    return [int(d) for d in key.split('_')]


carts_n=0
for r,line in enumerate(f):
    line=line.replace('\n','')
    for c,s in enumerate(line):
        if s in ['/','\\','+']:
            corners[rckey(r,c)]=s
        elif s in['v','>','^','<']:
            carts[rckey(r,c)]=[carts_n,s,0]
            carts_n+=1
            
    print(line)
    
f.close()

dir_dict={'>':[0,1],'<':[0,-1],'v':[1,0],'^':[-1,0]}
corner_f={'>':'^','^':'>','v':'<','<':'v'} # / corner
corner_b={'>':'v','v':'>','^':'<','<':'^'} # \ corner
intersec={'>':['^','>','v'],'v':['>','v','<'],'^':['<','^','>'],'<':['v','<','^']}


print(len(carts))
collisions = list()

while len(carts)>1:
    
    cart_list = list(carts.keys())
    cart_list.sort()
    cart_newlocs=list()
    new_carts=dict()
    carts_to_skip=list()
    
    for n,cart_rc in enumerate(cart_list):
        [r,c]=keyrc(cart_rc)
        [cart_n,new_dir,intersect_counter]=carts[cart_rc]
        if cart_n in carts_to_skip:
            #skip karretje betrokken bij een botsing
            print("skipped")
            continue
        
        [dr,dc]=dir_dict[new_dir]
        key=rckey(r+dr,c+dc)
        
        #Check collision with other carts
        if key in cart_newlocs or key in cart_list[n+1:]:
            print("knallen, collision!!!!", key)
            [y,x]=keyrc(key)
            collisions.append(str(x)+','+str(y))
            
            #This cart wont be added because of the continue, need to find the other cart
            print("remove carts")
            #Het karretje is al geweest en heeft een new plekje, verwijderen uit nieuwe lijst
            if key in new_carts:
                del new_carts[key]
                print("removed")
            #Het karretje moet nog komen:
            elif key in cart_list[n+1:]:
                carts_to_skip.append(carts[key][0])
                print("later skippen")
            continue
    
        #Check collision with corners, chancing the direction
        if key in corners:
            if corners[key]=='/':
                new_dir=corner_f[new_dir]
            elif corners[key]=='\\':
                new_dir=corner_b[new_dir]
            elif corners[key]=='+':
                new_dir=intersec[new_dir][intersect_counter%3]
                intersect_counter+=1
                #print("intersecting")
        
        cart_newlocs.append(key)
        new_carts[key]=[cart_n,new_dir,intersect_counter]
    
    carts=new_carts
    #print(cart_list)
   
[y,x]=keyrc(list(carts.keys())[0])

print("Part 1",collisions[0])
print("Part 2",str(x)+','+str(y))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))