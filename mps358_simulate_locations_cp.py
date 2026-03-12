###############################################################################
# Name: mps358_simulate_locations_cp.py
#
# Purpose: Simulate locations correlated to a resource layer and also with 
#          attraction towards a central place
###############################################################################

import pylab, math, random

infile = open('random_field_101.inp','r') # File containing resource layer
beta1 = 1 # beta1-value (strength of resource effect)
beta2 = -0.1 # the magnitude of beta 2 is the strength of attraction to a central point, when negative
case_no = 200 # Number of case samples
control_no = 2000 # Number of control samples
savefile = 'imgtemp.png' # Get file for saving plot
outfile = open('mps358_rsf_rf1_beta1_cp1.csv', 'w') # Get file for putting values out

# These control the colour bar: no need to modify
bottomcontour = -4
topcontour = 4
contourres = 1

# Landscape is a grid from 0 to boxsize in both width and length
boxsize = 100

# Location of central point
xcp = 50
ycp = 50

# Start the random number generator
random.seed()

# Write headers to out_file
outfile.write("Observed,x-val,y-val,resource,cp_dist\n")

# Get the contour z-values and calculated associated probabilities of being 
# there, where the probability is proportional to exp(beta1*layer(x))
z_array = [[]]
prob_present = [[]]
prob_present_sum = 0.0
infile.seek(0)
y_val = -1
for line in infile:
    y_val += 1
    if y_val <= boxsize:
        if y_val != 0:
            z_array += [[]]
            prob_present += [[]]
        split_line = line.rsplit()
        for x_val in range(len(split_line)):
            if x_val <= boxsize:
                z_array[y_val] += [float(split_line[x_val])]
                prob_present[y_val] += [math.exp(beta1*z_array[y_val][x_val]+
                                                 beta2*math.sqrt((x_val-xcp)**2+(y_val-ycp)**2))]
                prob_present_sum += prob_present[y_val][x_val]
infile.close()

# Normalise probabilities and calculate cumulative distribution
cum_dist = [[]]
cum_val = 0
for y_val in range(len(prob_present)):
    if y_val != 0:
        cum_dist += [[]]
    for x_val in range(len(prob_present[y_val])):
        prob_present[y_val][x_val] /= prob_present_sum
        cum_val += prob_present[y_val][x_val]
        cum_dist[y_val] += [cum_val]

# Find case samples
case_x = []
case_y = []
for case in range(case_no):
    # Draw a random number
    random_no = random.random()
    # Flag that we hav not yet found the position
    found = 0
    # Find the x- and y-values corresponding to this random draw
    for y_val in range(len(cum_dist)):
        for x_val in range(len(cum_dist[y_val])):
            if cum_dist[y_val][x_val] > random_no:
                case_x += [x_val]
                case_y += [y_val]
                outfile.write("1,%i,%i,%0.7f,%0.7f\n" % (x_val, y_val, z_array[y_val][x_val],
                                                         math.sqrt((x_val-xcp)**2+(y_val-ycp)**2)))

                # Flag that we have found the position
                found = 1
                break
        if found == 1:
            break
        
# Find control samples
control_x = []
control_y = []
for control in range(control_no):
    # Draw a random number
    random_no = random.random()
    # Get corresponding x- and y-values
    control_y += [int(math.floor(random_no*boxsize))]
    control_x += [int(math.floor((random_no-(float(control_y[control])/boxsize))*boxsize*boxsize))]
    stratum = math.floor(control/10)
    outfile.write("0,%i,%i,%0.7f,%0.7f\n" % (control_x[control], control_y[control], 
                                             z_array[control_y[control]][control_x[control]],
                                             math.sqrt((control_x[control]-xcp)**2+(control_y[control]-ycp)**2)))
outfile.close()
    
# Plot layer
filled_contours = pylab.contourf(z_array, origin='lower', extent=[0,boxsize,0,boxsize], levels=[float(x)/contourres for x in range(bottomcontour,topcontour)])
pylab.axis = ([0,boxsize,0,boxsize])
pylab.xlabel('Easting',fontsize=20)
pylab.ylabel('Northing',fontsize=20)
# Make a colorbar 
cbar = pylab.colorbar(filled_contours)

# Plot case values as black crosses
pylab.scatter(case_x, case_y, s=5, c='k', marker='o', edgecolors=None)

# Plot control values as black dots
pylab.scatter(control_x, control_y, s=1, c='k', marker='.', edgecolors=None)

# Save and show figure
pylab.savefig(savefile)
pylab.show()