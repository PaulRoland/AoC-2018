# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()


def get_linked_ind(marble_chain,start_index,n):
    # >0 CW
    # <0 CCW
    # chain should be [ind CCW,ind CW]
    ind=start_index
    if n>=0:
        for i in range(0,n):
            ind=marble_chain[ind][1]
    else:
        for i in range(0,-n):
            ind=marble_chain[ind][0]
    return ind


def print_chain(marble_chain):
    string=''
    ind=0
    for i in marble_chain:
        string+=str(ind)+' '
        ind=marble_chain[ind][1]
        if ind==0:
            break
    print(string)
    return

def marble_game(nplayers,end_marble):
    scores=[0 for a in range(0,nplayers)]
    marble=2
    
    player=0
    
    marble_chain=[[1,1],[0,0]]
    current_marble=1
    
    while marble!=end_marble:
        if marble%23==0:
            prev_7=get_linked_ind(marble_chain,current_marble,-7)
            prev_1=get_linked_ind(marble_chain,prev_7,-1)
            next_1=get_linked_ind(marble_chain,prev_7,1)
            
            #Change links to remove the number of n-7 out of the list
            marble_chain.append([-1,-1])
            marble_chain[prev_1][1]=next_1
            marble_chain[next_1][0]=prev_1
            
            #Add score
            scores[player]+=marble+prev_7
   
            #New current_marble is CW to prev_7
            current_marble=next_1
         
    
        else:
            #Find CW and 2xCW
            next_1=get_linked_ind(marble_chain,current_marble,1) #Number 1 clockwise
            next_2=get_linked_ind(marble_chain,current_marble,2) #Number 2 clockwise
            
            #Change links to add the new marble
            marble_chain.append([next_1,next_2])
            marble_chain[next_1][1]=marble
            marble_chain[next_2][0]=marble
        
            current_marble=marble
         
         
        marble+=1
        player=(player+1)%nplayers
    return max(scores)


nplayers=411
end_marble=71058
print("Part 1",marble_game(nplayers,end_marble))
print("Part 2",marble_game(nplayers,end_marble*100))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))