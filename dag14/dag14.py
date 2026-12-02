# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

inp=652601


#inp=9

recipes=[3,7]
elves=[0,1]

while len(recipes)<inp+10:
    new_recipe=recipes[elves[0]]+recipes[elves[1]]
    if new_recipe>=10:
        recipes.append(new_recipe//10)
    recipes.append(new_recipe%10)
    
    #update elves index
    elves[0]=(elves[0]+1+recipes[elves[0]])%len(recipes)
    elves[1]=(elves[1]+1+recipes[elves[1]])%len(recipes)
print("Part 1",''.join(str(d) for d in recipes[-10:]))


recipes=[3,7]
elves=[0,1]
digits=[int(d) for d in str(inp)]
storage=dict()
while True:
    new_recipe=recipes[elves[0]]+recipes[elves[1]]
    if new_recipe>=10:
        recipes.append(new_recipe//10)
    recipes.append(new_recipe%10)
  
    #update elves index
    elves[0]=(elves[0]+1+recipes[elves[0]])%len(recipes)
    elves[1]=(elves[1]+1+recipes[elves[1]])%len(recipes) 
    
    if recipes[-6:]==digits[-6:]:
        p2=len(recipes)-6
        break
    if recipes[-7:-1]==digits[-6:]:
        p2=len(recipes)-7
        break
    
    
    if len(recipes)%1000000==0:
        print(len(recipes))

            

print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))