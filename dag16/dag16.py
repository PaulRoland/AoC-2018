# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
import re
start_time = time.time_ns()

def reduce(dictionary):
    print('\n')
    removed=set()
    new_dict=dict()
    counter=0
    min_length=2
    while len(removed)<len(dictionary):
        for key in dictionary:
            left_set=dictionary[key]-removed
            min_length=min(min_length,len(left_set))
            if len(left_set)==1:
                value=(list(left_set)[0])
                removed.add(value)
                new_dict[key]=value
        
        counter+=1
        if min_length>1:
            print("Lijst onbepaald")
            return dictionary
        
        if counter>len(dictionary):
            print("Lijst heeft geen unieke oplossing")
            return {}
    return new_dict

def perf_instr(opcodes,code,A,B,C,reg):
    if opcodes[code]=='addr': reg[C]=reg[A]+reg[B]
    if opcodes[code]=='addi': reg[C]=reg[A]+B
    if opcodes[code]=='mulr': reg[C]=reg[A]*reg[B]
    if opcodes[code]=='muli': reg[C]=reg[A]*B
    if opcodes[code]=='banr': reg[C]=reg[A]&reg[B]
    if opcodes[code]=='bani': reg[C]=reg[A]&B
    if opcodes[code]=='borr': reg[C]=reg[A]|reg[B]
    if opcodes[code]=='bori': reg[C]=reg[A]|B
    if opcodes[code]=='setr': reg[C]=reg[A]
    if opcodes[code]=='seti': reg[C]=A
    if opcodes[code]=='gtir': reg[C]=int(A>reg[B])
    if opcodes[code]=='gtri': reg[C]=int(reg[A]>B)    
    if opcodes[code]=='gtrr': reg[C]=int(reg[A]>reg[B])     
    if opcodes[code]=='eqir': reg[C]=int(A==reg[B])
    if opcodes[code]=='eqri': reg[C]=int(reg[A]==B)    
    if opcodes[code]=='eqrr': reg[C]=int(reg[A]==reg[B])
    return reg
                   

def test_instr(before,opcode,after):
    Ai,Bi,Ci=opcode[1:]
    Ar,Br=[before[Ai],before[Bi]]
    Cr=after[Ci]

    options=list()
    if Ar+Br==Cr:options.append('addr')
    if Ar+Bi==Cr: options.append('addi')
    if Ar*Br==Cr: options.append('mulr')
    if Ar*Bi==Cr:options.append('muli')
    if Ar&Br==Cr:options.append('banr')
    if Ar&Bi==Cr:options.append('bani')   
    if Ar|Br==Cr:options.append('borr')
    if Ar|Bi==Cr:options.append('bori')
    if Ar==Cr:options.append('setr')
    if Ai==Cr: options.append('seti')
    if int(Ai>Br)==Cr:options.append('gtir')
    if int(Ar>Bi)==Cr:options.append('gtri')
    if int(Ar>Br)==Cr:options.append('gtrr')
    if int(Ai==Br)==Cr:options.append('eqir')
    if int(Ar==Bi)==Cr:options.append('eqri')
    if int(Ar==Br)==Cr:options.append('eqrr')

    return options


f = open("input.txt", "r")
prev_line=''
instr=[[],[],[]]
counter=0
total=0
opcodes=dict()
for i,line in enumerate(f):
    if '8 2 0 0' in line:
        break
    if line=='\n':
        continue
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')

    prev_line=line
    instr[i%4]=[int(d) for d in re.findall(r'\d+',line)]


    if i%4==2:
        total+=1
        options = test_instr(instr[0], instr[1], instr[2])
        if len(options)>=3:
            counter+=1
        opcode=instr[1][0]
        if opcode in opcodes:
            opcodes[opcode]=set(options).intersection(opcodes[opcode])
        else:
            opcodes[opcode]=set(options) 
program=list()
program.append([8,2,0,0])
for n,line in enumerate(f):
    program.append([int(d) for d in re.findall(r'\d+',line)])
    
f.close()

opcodes_reduced=reduce(opcodes)

reg=[0,0,0,0]
for [code,A,B,C] in program:
    reg=perf_instr(opcodes_reduced,code,A,B,C,reg)
    print(reg)
    



print("Part 1",counter,total)
print("Part 2",reg[0])
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))