# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

def perf_instr(code,A,B,C,reg,ip,ip_reg,count):

    reg[ip_reg]=ip
    if code=='addr': reg[C]=reg[A]+reg[B]
    if code=='addi': reg[C]=reg[A]+B
    if code=='mulr': reg[C]=reg[A]*reg[B]
    if code=='muli': reg[C]=reg[A]*B
    if code=='banr': reg[C]=reg[A]&reg[B]
    if code=='bani': reg[C]=reg[A]&B
    if code=='borr': reg[C]=reg[A]|reg[B]
    if code=='bori': reg[C]=reg[A]|B
    if code=='setr': reg[C]=reg[A]
    if code=='seti': reg[C]=A
    if code=='gtir': reg[C]=int(A>reg[B])
    if code=='gtri': reg[C]=int(reg[A]>B)
    if code=='gtrr': reg[C]=int(reg[A]>reg[B])
    if code=='eqir': reg[C]=int(A==reg[B])
    if code=='eqri': reg[C]=int(reg[A]==B)    
    if code=='eqrr':
        #
        print("eqrr",reg[A],reg[B],reg[C],A,B,C)
        options.append([reg[A],count])
        reg[C]=int(reg[A]==reg[B])
    ip=reg[ip_reg]
    ip+=1
    return reg,ip

f = open("input.txt", "r")
prev_line=''
instr=[[],[],[]]
counter=0
total=0
opcodes=dict()
program=list()
for n,line in enumerate(f):
    if '#' in line:
        ip_reg = int(line.split(' ')[1])
        continue
    code=[line.split(' ')[0]]
    code.extend([int(d) for d in line.split(' ')[1:]])
    program.append(code)
    
f.close()

options=list()
ip=0
#reg=[202209,0,0,0,0,0]
reg=[1,0,0,0,0,0]
prev_value=1
count=0
while ip<len(program):
    count+=1
    [code,A,B,C] = program[ip]
    old_ip=ip
    old_reg=list(reg)

    reg,ip=perf_instr(code,A,B,C,reg,ip,ip_reg,count)
    #print(count,ip,reg,code,A,B,C)
    if reg[5]!=prev_value:
        #print(code,A,B,C,ip)
        #print(old_reg,reg)
        prev_value=reg[5]
        

print("Part 1",options[0])
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))


N=202209
numbers=list()

while N not in numbers:
    numbers.append(N)   
    F=((10828530+(N&255))*65899)&16777215
    print(N,F)
    factor = N//256
    while factor>3:
        factor = N//256
        if factor*256==N: factor+=1
        #factor 789
        F=(((((factor&255)+F)&16777215)*65899)&16777215)
        print(F,N)
    N=F
    print(F,N)  
print(numbers)

unique=list()
indices=list()
for [n,ind] in options:
    if n in unique:
        break
    unique.append(n)
    indices.append(ind)
    
