# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
import copy
start_time = time.time_ns()
def print_maze(maze):
    for l in maze:
        string=''
        extrastring=''
        for s in l:
            if s[0]=='E' or s[0]=='G': extrastring+=s+','
            string+=s[0]
        print(string,extrastring)
    print("")
            
def closest_enemy_attack(maze,y,x,look_for):
    #Closest enemy in reading order
    hit,ey,ex=[False,-1,-1] 
    min_hp,min_id,min_eap=[999,-1,-1]

    dirs=[[-1,0],[0,-1],[0,1],[1,0]]
    for [dy,dx] in dirs:
        if maze[y+dy][x+dx][0]==look_for: 
            [ehp,eap,emob_id]=[int(d) for d in maze[y+dy][x+dx][2:-1].split(',')]            
            hit=True

            if ehp<min_hp:
                min_hp,min_eap,min_id,ey,ex=[ehp,eap,emob_id,y+dy,x+dx]

    return [hit,ey,ex,min_hp,min_eap,min_id]    

def closest_enemy_move(maze,y,x,look_for):
    #print("Mob",y,x,"look_for",look_for)
    #No move if next to an enemy
    if maze[y-1][x][0]==look_for: return [1,y,x]
    if maze[y+1][x][0]==look_for: return [1,y,x]
    if maze[y][x-1][0]==look_for: return [1,y,x]
    if maze[y][x+1][0]==look_for: return [1,y,x]
    
    dirs=[[-1,0],[0,-1],[0,1],[1,0]]
    shortest_path=[[999 for _ in range(0,len(maze[0]))] for _ in range(0,len(maze))]

    stack = [[y,x,0,[]]]
    while len(stack)>0:
        [y,x,l,p]=stack.pop(0)
        for [dy,dx] in dirs:
            if maze[y+dy][x+dx]=='#':
                continue
            if maze[y+dy][x+dx][0]==look_for:
                #Poppetje gevonden
                #print("enemy gevonden!",y+dy,x+dx,p,look_for,"length",l+1)
                return [1,p[0][0],p[0][1]]

            if maze[y+dy][x+dx]=='.':
                if shortest_path[y+dy][x+dx] > l+1:
                    shortest_path[y+dy][x+dx]=l+1
                    new_p=list(p)
                    new_p.append([y+dy,x+dx])
                    stack.append([y+dy,x+dx,l+1,new_p])
    #print("Geen move gevonden")
    return [0,-1,-1]


def sortkey(element):
    return element[0]*1000+element[1]


def fight_battle(maze,mobs_count,attack_offset):
    look_for_enemy={'E':'G','G':'E'}
    counter=0
    while True:
        move_gevonden=False
        mobs_had=list()
        for r,line in enumerate(maze):
            for c,s in enumerate(line):
                if s=='#': continue
                if s=='.': continue
            
                cr=r
                cc=c
    
                [hp,ap,mob_id]=[int(d) for d in s[2:-1].split(',')]
                #Breek af als we deze al hebben behandeld
                if mob_id in mobs_had:
                    continue
                mobs_had.append(mob_id)
                
                if mobs_count['E']==0 or mobs_count['G']==0:
                    #print("Ronde is niet af maar nu is het klaar!",counter)
                    return maze,counter
                
                ##Move fase
                [check,cr,cc]=closest_enemy_move(maze,r,c,look_for_enemy[s[0]])
                if check==1:
                    maze[r][c]='.'
                    maze[cr][cc]=s
                    move_gevonden=True
    
                ##Attack fase
                [check,er,ec,ehp,eap,emob_id]=closest_enemy_attack(maze,cr,cc,look_for_enemy[s[0]])
                if check==True:
                    #rint("enemy dichtbij, lekker slaan!")
    
                    ehp-=ap
                    if s[0]=='E':
                        ehp-=attack_offset
                    #print(ehp,er,ec)
                    if ehp>0:
                        maze[er][ec]=maze[er][ec][:2]+str(ehp)+','+str(eap)+','+str(emob_id)+')'
                        #print("goede klap maar nog niet dood",mob_id,emob_id,ehp)
                    else:
                        maze[er][ec]='.'
                        #print("wat een klap")
                        mob_counts[look_for_enemy[s[0]]]-=1
        if move_gevonden==True:
            counter+=1


f = open("input.txt", "r")
maze=list()
mob_id=0
mob_counts_start={'G':0,'E':0}
for row,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    grid_line=list()
    for col,s in enumerate(line):
        if s=='G':
            grid_line.append('G(200,3,'+str(mob_id)+')')
            mob_id+=1
            mob_counts_start['G']+=1
        elif s=='E':
            grid_line.append('E(200,3,'+str(mob_id)+')')
            mob_id+=1
            mob_counts_start['E']+=1
        else:
            grid_line.append(s)

    maze.append(grid_line)
f.close()


rounds=0
#print_maze(maze)
start_maze=list(maze)
totals=list()
attack_offset=0
print("Start")
print_maze(maze)
while True:
    mob_counts=mob_counts_start.copy()
    maze=copy.deepcopy(start_maze)

    finished_maze,finished_rounds=fight_battle(maze,mob_counts,attack_offset)

    total=0
    for r,line in enumerate(finished_maze):
        for c,s in enumerate(line):
            if s=='#': continue
            if s=='.': continue
        
            score=int(s[2:-1].split(',')[0])
            total+=score
    totals.append(total*(finished_rounds))
    print("Attack offset",attack_offset)
    print(mob_counts)
    print_maze(maze)

    
    
    if mob_counts['E']==mob_counts_start['E']:
        break
    
    attack_offset+=1
                 
    

print("Part 1",totals[0])
print("Part 2",totals[-1])
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))