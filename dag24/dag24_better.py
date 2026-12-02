# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
import re
start_time = time.time_ns()
from dataclasses import dataclass

@dataclass
class Army:
    effective_power: int
    initiative: int
    number: int
    hp: int
    damage: int
    damage_type: str
    weaknesses: list
    immunities: list
    team: str
    counter:int
    was_selected:bool
    enemy_selection: int
    damage_factor: int
    boost: int  

def army_order_selection_phase(armies):
    army_stats=list()
    for n,army in enumerate(armies):
        army_stats.append([army.effective_power,army.initiative,n])
    army_stats.sort(reverse=True)
    index_list=list()
    for [a,b,c] in army_stats:
        index_list.append(c)
    return index_list
    
def army_order_battle_phase(armies):
    army_stats=list()
    for n,army in enumerate(armies):
        army_stats.append([army.initiative,n])
    army_stats.sort(reverse=True)
    index_list=list()
    for [a,c] in army_stats:
        index_list.append(c)
    return index_list
    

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

def load_armies():
    armies=list()
    f = open("input.txt", "r")
    army='immune'
    counter=0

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
        armies.append(Army(n*dmg,init,n,hp,dmg,damage_type,weaknesses,immunities,army,counter,False,99,1,0))
    f.close()
    return armies

#Battle selection phase
def fight_battle(armies):
        
    while True:
        army_order=army_order_selection_phase(armies)
        for ind1 in army_order:
            attacker=armies[ind1]
    
            max_damage=0
            selected_def_ep=0
            selected_def_init=0
            selected_enemy=99
            selected_factor=1
            
            for ind2 in army_order:
                defender=armies[ind2]
    
                #Army already selected
                if defender.was_selected==True: continue
            
                #Same team
                if attacker.team==defender.team: continue
                #Chosen already dead
                if defender.number ==0: continue 
               
                factor=1
                #Defender weak to
                if attacker.damage_type in defender.weaknesses: factor = 2
                
                #Defender immune to
                if attacker.damage_type in defender.immunities: factor = 0
                
                damage=factor*attacker.number*(attacker.damage+attacker.boost)
                effective_power=defender.effective_power
                def_init=defender.initiative
    
                if damage<=0:
                    continue
                update=False
                if damage>max_damage:
                    update=True
                elif damage==max_damage and effective_power>selected_def_ep:
                    update=True
                elif damage==max_damage and effective_power==selected_def_ep and def_init>selected_def_init:
                    update=True
                    
                if update==True:
                    max_damage=damage
                    selected_enemy=ind2
                    selected_def_ep=effective_power
                    selected_def_init=def_init
                    selected_factor=factor
                    
            if max_damage>0 and selected_enemy<99:
                #save selection
                armies[ind1].enemy_selection=selected_enemy
                armies[ind1].damage_factor=selected_factor
                armies[selected_enemy].was_selected=True
    
        #Attacking phase
        army_order=army_order_battle_phase(armies)
        for ind1 in army_order:
            attacker=armies[ind1]
            
            if attacker.enemy_selection<99:
                defender=armies[attacker.enemy_selection]
                total_damage=attacker.number*(attacker.damage+attacker.boost)*attacker.damage_factor
                enemies_killed=min(total_damage//defender.hp,defender.number)
                defender.number=defender.number-enemies_killed
    
        #Reset fase
        totals={'immune':0,'infection':0}
        for army in armies:
            army.effective_power=army.number*(army.damage+army.boost)
            army.was_selected=False
            army.enemy_selection=99
            
            #Tel totaal aantal opties
            totals[army.team]=totals[army.team]+army.number
        if totals['immune']==0 or totals['infection']==0:
            return totals
        if totals==prev_totals:
            return totals
        prev_totals['immune']=int(totals['immune'])
        prev_totals['infection']=int(totals['infection']) 


armies=load_armies()
prev_totals={'immune':0,'infection':0}
print("Part 1",fight_battle(armies)['infection'])
boost=0
while True:
    armies=load_armies()
    
    for army in armies:
        if army.team=='immune':
            army.boost=boost
            army.effective_power=(army.damage+army.boost)*army.number
    prev_totals={'immune':0,'infection':0}
    uitslag=fight_battle(armies)
    if uitslag['immune']>0 and uitslag['infection']==0:
        break
    boost+=1
    
print("Part 2", uitslag['immune'])
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))