# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

f = open("input.txt", "r")
entries=list()
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','').replace('[','').replace(']','').replace('#','')
    [date,t,action,number]=line.split(' ')[:4]

    entries.append([date+'-'+t,action,number,date,t])
f.close()
entries.sort()

guard,start,end=[0,0,0]
max_sleeptime=0
sleeps=dict()
minutes=[ [] for i in range(0,61)]
for entry in entries:
    if 'Guard' in entry:
        guard=int(entry[2])
    elif 'falls' in entry:
        start=int(entry[4][3:])
    elif 'wakes' in entry:
        end=int(entry[4][3:])
        minute_list=list(range(start,end))
        
        if guard in sleeps:
            sleeps[guard].extend(minute_list)
        else:
            sleeps[guard]=minute_list
        
        for minute in minute_list:
            minutes[minute].extend([guard])

max_guard=0
max_length=0
for guard in sleeps:
    if len(sleeps[guard])>max_length:
        max_length=len(sleeps[guard])
        max_guard=guard
print("Max guard:",max_guard)

best_minute=0
best_n=0
for i in range(0,61):
    n=sleeps[max_guard].count(i)
    if n>best_n:
        best_n=n
        best_minute=i
print("Max minute:",best_minute)    
print("Part 1",max_guard*best_minute)

max_guard=0
best_n=0
best_minute=0
for i in range(0,61):
    for guard in sleeps:
        n=minutes[i].count(guard)
        if n>best_n:
            best_n=n
            best_minute=i
            max_guard=guard
print(best_minute,max_guard)



print("Part 2",best_minute*max_guard)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))