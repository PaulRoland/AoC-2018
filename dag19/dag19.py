# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

def perf_instr(code,A,B,C,reg,ip,ip_reg):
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

ip=0
reg=[0,0,0,0,0,0]
prev_value=100
while ip<len(program):
    [code,A,B,C] = program[ip]
    reg,ip=perf_instr(code,A,B,C,reg,ip,ip_reg)
    #print(ip,reg)
    if reg[0]!=prev_value:
        print(ip,reg)
        prev_value=reg[0]

print("Part 1",reg[0])

#Totaal is de Som van de factoren waardoor het deelbaar is:
    
n=10551260
total=0
for i in range(1,n+1):
    if n%i==0:
        total+=i
print(total)

print("Part 2",total)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))