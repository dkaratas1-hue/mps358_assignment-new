###############################################################################
# Name: mps358_sim_path_rsa_cp.py
#
# Purpose: Simulate path through a resource layer with central point attraction
#          and controls for both iSSA and RSA
###############################################################################

import pylab, math, random

infile = open('random_field_101.inp','r') # File containing resource layer
beta1 = 1 # beta1-value (strength of resource effect)
beta2 = 0.1 # beta2-value (strength of central place attraction)
cpx = 50 # x-location of central place
cpy = 50 # y-location of central place
kappa = 0.2 # kappa-value (parameter of step length distribution)
case_no = 200 # Number of cases
control_no = 10 # Number of controls per case
minsl = 0.78101 # Assumed step length if staying in same cell

savefile = 'imgtemp.png' # Get file for saving plot
outfile_issa = open('mps358_path_issa_beta1_1_beta2_0.1_kappa0.2.csv', 'w') # Get file for putting values out for iSSA
outfile_rsa = open('mps358_path_rsa_beta1_1_beta2_0.1_kappa0.2.csv', 'w') # Get file for putting values out for RSA
lambda_emp_file = open('mps358_emplambda1.txt', 'w') # Get file for printing empirical value of lambda

# These control the colour bar: no need to modify
bottomcontour = -4
topcontour = 4
contourres = 1

# Landscape is a grid from 0 to boxsize in both width and length
boxsize = 100

# Start the random number generator
random.seed()

# Write headers to outfile_issa and outfile_rsa
outfile_issa.write("Observed,strata,x-val,y-val,resource,StepLength,cp_dist\n")
outfile_rsa.write("Observed,x-val,y-val,resource,cp_dist\n")

# Get the contour z-values and calculated associated probabilities of being 
# there, where the probability is proportional to exp(beta1*layer(x)+beta2*|x-x_c|)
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
                cp_dist = math.sqrt((float(x_val-cpx))**2+(float(y_val-cpy))**2)
                prob_present[y_val] += [math.exp(beta1*z_array[y_val][x_val]-
                                                 beta2*cp_dist)]
                prob_present_sum += prob_present[y_val][x_val]
infile.close()

# Find case samples
case_x = [boxsize/2]
case_y = [boxsize/2]
control_x = []
control_y = []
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
            sl = max(minsl,math.sqrt((float(x_val-case_x[case-1]))**2+(float(y_val-case_y[case-1]))**2))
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
                step_length = max(minsl,math.sqrt((float(x_val-case_x[case-1]))**2+(float(y_val-case_y[case-1]))**2))
                cum_step_length += step_length
                cp_dist = math.sqrt((float(x_val-cpx))**2+(float(y_val-cpy))**2)
                outfile_issa.write("1,%i,%i,%i,%0.7f,%0.7f,%0.7f\n" % (case, x_val, y_val, z_array[y_val][x_val], step_length,cp_dist))
                outfile_rsa.write("1,%i,%i,%0.7f,%0.7f\n" % (x_val, y_val, z_array[y_val][x_val],cp_dist))

                # Flag that we have found the position
                found = 1
                break
        if found == 1:
            break

# Find empirical lambda: 1/average-step-length
lambda_emp = (case_no-1)/cum_step_length
lambda_emp_file.write("%0.10f\n" % lambda_emp)        
lambda_emp_file.close()
        
# Find control samples: iSSA
for case in range(1,case_no):
    for control in range(control_no):
        # Draw a random number
        random_no = random.random()
        # Calculate the cumulative distribution
        cum_dist = [[]]
        cum_val = 0
        for y_val in range(boxsize):    
            if y_val != 0:
                cum_dist += [[]]
            for x_val in range(boxsize):
                sl = max(minsl,math.sqrt((float(x_val-case_x[case-1]))**2+(float(y_val-case_y[case-1]))**2))
                cum_val += math.exp(-lambda_emp*sl)/sl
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
                    control_x += [x_val]
                    control_y += [y_val]
                    step_length = max(minsl,math.sqrt((float(x_val-case_x[case-1]))**2+(float(y_val-case_y[case-1]))**2))
                    cp_dist = math.sqrt((float(x_val-cpx))**2+(float(y_val-cpy))**2)
                    outfile_issa.write("0,%i,%i,%i,%0.7f,%0.7f,%0.7f\n" % (case, x_val, y_val, z_array[y_val][x_val], step_length,cp_dist))
                    # Flag that we have found the position
                    found = 1
                    break
            if found == 1:    
                break
outfile_issa.close()
    
# Find control samples: RSA
control_x = []
control_y = []
for control in range(control_no*case_no):
    # Draw a random number
    random_no = random.random()
    # Get corresponding x- and y-values
    control_y += [int(math.floor(random_no*boxsize))]
    control_x += [int(math.floor((random_no-(float(control_y[control])/boxsize))*boxsize*boxsize))]
    stratum = math.floor(control/10)
    cp_dist = math.sqrt((float(control_x[control]-cpx))**2+(float(control_y[control]-cpy))**2)
    outfile_rsa.write("0,%i,%i,%0.7f,%0.7f\n" % (control_x[control], control_y[control], z_array[control_y[control]][control_x[control]],cp_dist))
outfile_rsa.close()

# Plot layer
filled_contours = pylab.contourf(z_array, origin='lower', extent=[0,boxsize,0,boxsize], levels=[float(x)/contourres for x in range(bottomcontour,topcontour)])
pylab.xlabel('Easting',fontsize=20)
pylab.ylabel('Northing',fontsize=20)
# Make a colorbar 
cbar = pylab.colorbar(filled_contours)

# Plot case values as big black dots
pylab.scatter(case_x, case_y, s=5, c='k', marker='o', edgecolors=None)

# Plot control values as small black dots
pylab.scatter(control_x, control_y, s=1, c='k', marker='.', edgecolors=None)

# Save and show figure
pylab.savefig(savefile)
pylab.show()