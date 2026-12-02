# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""
def collapse(product):
    while True:
        start_length=len(product)
        
        for ltr_i in range(0,26):
            ltr_l=97+ltr_i
            ltr_u=65+ltr_i
            product=product.replace(chr(ltr_l)+chr(ltr_u),'')
            product=product.replace(chr(ltr_u)+chr(ltr_l),'')
        
        if len(product)==start_length:
            break
    return len(product),product


import time
start_time = time.time_ns()

f = open("input.txt", "r")
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    start_product=line
f.close()

min_score=10**99
start_product=collapse(start_product)[1]
for ltr_i in range(0,26):
    ltr_l=97+ltr_i
    ltr_u=65+ltr_i
    product=start_product
    product=product.replace(chr(ltr_l),'').replace(chr(ltr_u),'')
    min_score=min(min_score,collapse(product)[0])

print("Part 1",len(start_product))
print("Part 2",min_score)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))