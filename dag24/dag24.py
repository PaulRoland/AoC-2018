# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
import re
start_time = time.time_ns()

def decode_line(line):
    [n,hp,dmg,init]=[int(d) for d in re.findall('\d+',line)]
    
    line=line.replace(';',')')
    damage_type=line.split(' ')[line.split(' ').index('damage')-1]
    weaknesses=[]
    weak_to=line.split('weak to ')
    if len(weak_to)>1:
        end_loc=weak_to[1].find(')')
        weaknesses=weak_to[1][:end_loc].split(', ')
    
    immunities=[]
    immune_to=line.split('immune to ')
    if len(immune_to)>1:
        end_loc=immune_to[1].find(')')
        immunities=immune_to[1][:end_loc].split(',')
    
    return [n,hp,dmg,init,damage_type,weaknesses,immunities]
    

f = open("input.txt", "r")
armies=list()
army='immune'
counter=0
boost=0
for i,line in enumerate(f):
    if 'Immune System' in line:
        continue
    if 'Infection' in line:
        army='infection'
        counter=0
        continue
    if len(line)<4:
        continue
    
    counter+=1
    [n,hp,dmg,init,damage_type,weaknesses,immunities] = decode_line(line)
    if army=='immune':
        dmg+=boost
    taken=0
    selection=99
    dmg_factor=1
    armies.append([n*dmg,init,n,hp,dmg,init,damage_type,weaknesses,immunities,army,counter,taken,selection,dmg_factor])
    
f.close()

#Battle selection phase
while True:
    print("New Round!")
    selected=list()
    armies.sort(reverse=True)
    for ind1 in range(0,len(armies)):
        attacker=armies[ind1]

        max_damage=0
        selected_def_ep=0
        selected_def_init=0
        selected_enemy=99
        selected_factor=1
        for ind2 in range(0,len(armies)):
            defender=armies[ind2]
            #Army already selected
            if defender[11]==1:
                continue
            #Same army
            if attacker[9]==defender[9]:
                continue
            #Chosen already dead
            if defender[2]==0:
                continue            
            factor=1
            #Defender weak to
            if attacker[6] in defender[7]: factor=2
            #Defender immune to
            if attacker[6] in defender[8]: factor=0
            
            damage=factor*attacker[0]
            print(damage)
            effective_power=defender[0]
            def_init=defender[1]
            if damage<=0:
                continue
    
            if damage>max_damage:
                max_damage=damage
                selected_enemy=ind2
                selected_def_ep=effective_power
                selected_def_init=def_init
                selected_factor=factor
            elif damage==max_damage:
                max_damage=damage
                if effective_power>selected_def_ep:
                    selected_enemy=ind2
                    selected_def_ep=effective_power
                    selected_def_init=def_init
                    selected_factor=factor
                elif effective_power==selected_def_ep:
                    if def_init>selected_def_init:
                        selected_enemy==ind2
                        selected_def_ep=effective_power
                        selected_def_init=def_init
                        selected_factor=factor
        
        if max_damage>0 and selected_enemy<99:
            #save selection
            print(armies[ind1][9],selected_enemy)
            armies[ind1][12]=selected_enemy
            armies[ind1][13]=selected_factor
            armies[selected_enemy][11]=1
            print(armies[ind1][9],armies[ind1][10],'would deal',max_damage,'to',armies[selected_enemy][9],armies[selected_enemy][10])
    
    #Attacking phase
    attack_order=sorted(armies,key=lambda x: int(x[1]),reverse=True)
    attack_order_index=[armies.index(d) for d in attack_order]
    
    for ind1 in attack_order_index:
        [_,_,n_atk,_,dmg,_,_,_,_,team_atk,count_atk,_,ind2,factor]=armies[ind1]
    
        if dmg>0 and ind2<99:
            [_,_,n_def,hp_def,_,_,_,_,_,team_def,count_def,_,_,_]=armies[ind2]
            total_damage=n_atk*dmg*factor
            
            enemies_killed=min(total_damage//hp_def,n_def)
            n_def=n_def-enemies_killed
            print(team_atk,count_atk,'deals',total_damage,'to',team_def,count_def,'..Enemies killed',enemies_killed)
            armies[ind2][2]=n_def
    
    
    #Reset fase
    totals=dict()
    totals['immune']=0
    totals['infection']=0
    for ind1 in attack_order_index:
        #set effective power
        armies[ind1][0]=armies[ind1][2]*armies[ind1][4]
        armies[ind1][12]=99
        armies[ind1][11]=0
        totals[armies[ind1][9]]=totals[armies[ind1][9]]+armies[ind1][2]
    print(totals['immune'],totals['infection'])
    if totals['immune']==0 or totals['infection']==0:
        if totals['immune']>0:
            print("immune won with",totals['immune'])
        if totals['infection']>0:
            print("infected won with",totals['infection'])
        break
    
print("Part 1")
print("Part 2")
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))