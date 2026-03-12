###############################################################################
# Name: mps358_sim_path_ud.py
#
# Purpose: Simulate path through a resource layer and output resulting UD
###############################################################################

import math, random

# File containing resourcelayer
infile = open('random_field_101.inp','r')
# beta-value (strength of resource effect)
beta = 1
# kappa-value (parameter of step length distribution)
kappa = 0.2
# Number of case samples
case_no = 10000
# File for output UD
out_file = open('mps358_ud.txt','w')
# Landscape size
box_width = 100

# Start the random number generator
random.seed()

# Get the contour z-values and calculated associated probabilities of being 
# there, where the probability is proportional to exp(beta*layer(x))
z_array = [[]]
prob_present = [[]]
prob_present_sum = 0.0
infile.seek(0)
y_val = -1
for line in infile:
    y_val += 1
    if y_val < box_width:
        if y_val != 0:
            z_array += [[]]
            prob_present += [[]]
        split_line = line.rsplit()
        for x_val in range(len(split_line)):
            if x_val < box_width:
                z_array[y_val] += [float(split_line[x_val])]
                prob_present[y_val] += [math.exp(beta*z_array[y_val][x_val])]
                prob_present_sum += prob_present[y_val][x_val]
infile.close()

# Set up array of zeros for storing UD
ud = [[]]
for y_val in range(box_width):
    if y_val != 0:
        ud += [[]]
    for x_val in range(box_width):
        ud[y_val] += [0.0]

# Find locations
case_x = [box_width/2]
case_y = [box_width/2]
cum_step_length = 0
for case in range(1,case_no):
    # Draw a random number
    random_no = random.random()
    # Calculate the cumulative distribution
    cum_dist = [[]]
    cum_val = 0
    for y_val in range(len(prob_present)):
        if y_val != 0:
            cum_dist += [[]]
        for x_val in range(len(prob_present[y_val])):
            sl = max(1,math.sqrt((float(x_val-case_x[case-1]))**2+(float(y_val-case_y[case-1]))**2))
            cum_val += prob_present[y_val][x_val]*math.exp(-kappa*sl)/sl
            cum_dist[y_val] += [cum_val]
    # Normalise probabilities 
    for y_val in range(len(cum_dist)):
        for x_val in range(len(cum_dist[y_val])):
            cum_dist[y_val][x_val] /= cum_val
    
    # Flag that we have not yet found the position
    found = 0
    # Find the x- and y-values corresponding to this random draw
    for y_val in range(len(cum_dist)):
        for x_val in range(len(cum_dist[y_val])):
            if cum_dist[y_val][x_val] > random_no:
                case_x += [x_val]
                case_y += [y_val]
                ud[y_val][x_val] += 1.0/float(case_no) # update UD
                # Flag that we have found the position
                found = 1
                break
        if found == 1:
            break
    
    # Print counter to screen for keeping track of time
    if case % 1000 == 0:
        print(case)
        
# Put out UD
for y_val in range(box_width):
    for x_val in range(box_width):
        if x_val == box_width - 1:
            out_file.write("%0.10f\n" % ud[y_val][x_val])
        else:
            out_file.write("%0.10f\t" % ud[y_val][x_val])