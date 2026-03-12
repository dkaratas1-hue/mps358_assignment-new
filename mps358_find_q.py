###############################################################################
# Name: mps358_find_q.py
#
# Purpose: Find the best fit q-value from MPS358 Lecture 4
###############################################################################

import math, random
from scipy.optimize import minimize

# File containing resource layer
resfile = open('random_field_101.inp','r')
# File containing UD
udfile = open('mps358_ud.txt','r')
# beta-value (strength of resource effect)
beta = 1
# Landscape size
box_width = 100

# Start the random number generator
random.seed()

# Get the resource array; also calculate exp(beta*r(x)) and exp(2*beta*r(x))
res_array = [[]]
expbetar = [[]]
exp2betar = [[]]
expbetar_sum = 0.0
exp2betar_sum = 0.0
resfile.seek(0)
y_val = -1
for line in resfile:
    y_val += 1
    if y_val < box_width:
        if y_val != 0:
            res_array += [[]]
            expbetar += [[]]
            exp2betar += [[]]
        split_line = line.rsplit()
        for x_val in range(len(split_line)):
            if x_val < box_width:
                res_array[y_val] += [float(split_line[x_val])]
                expbetar[y_val] += [math.exp(beta*res_array[y_val][x_val])]
                expbetar_sum += expbetar[y_val][x_val]
                exp2betar[y_val] += [math.exp(2*beta*res_array[y_val][x_val])]
                exp2betar_sum += exp2betar[y_val][x_val]
resfile.close()

# Get the UD values
udfile.seek(0)
ud = [[]]
y_val = -1
for line in udfile:
    y_val += 1
    if y_val < box_width:
        if y_val != 0:
            ud += [[]]
        split_line = line.rsplit()
        for x_val in range(len(split_line)):
            if x_val < box_width:
                ud[y_val] += [float(split_line[x_val])]
udfile.close()

# Function for finding the distance between UD and (1-q)*exp(beta*r(x))+q*exp(2*beta*r(x))
def find_dist(q_val):
    dist = 0.0
    for y_val in range(box_width):
        for x_val in range(box_width):
            dist += abs(ud[y_val][x_val] - 
                        (((1-q_val)*expbetar[y_val][x_val]+q_val*exp2betar[y_val][x_val])/
                         ((1-q_val)*expbetar_sum+q_val*exp2betar_sum)))
    return(dist)
            
# Find the q that minimises the distance between UD and (1-q)*exp(beta*r(x))+q*exp(2*beta*r(x))
min_q = minimize(find_dist, 0.5, method = 'Nelder-Mead', bounds = [(0,1)])
print(min_q.x[0])
