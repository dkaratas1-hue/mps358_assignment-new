###############################################################################
# Name: mps358_plot_res.py
#
# Purpose: Plot a given resource layer UD
###############################################################################

from matplotlib import pyplot as plt

# File containing resource layer
resfile = open('mps358_landscape_R5.inp','r')

# Get the resource array
res_array = [[]]
resfile.seek(0)
y_val = -1
for line in resfile:
    y_val += 1
    if y_val != 0:
        res_array += [[]]
    split_line = line.rsplit()
    for x_val in range(len(split_line)):
        res_array[y_val] += [float(split_line[x_val])]
resfile.close()

fig = plt.figure()
fig.set_size_inches(17,6)
# Plot resource layer
fig.add_subplot(1,1,1)
filled_contours = plt.contourf(res_array, origin='lower', extent=[0,99,0,99], levels=[float(x)/4 for x in range(-4,5)],cmap=plt.cm.Greens)
plt.ylabel('Northing',fontsize=20)
plt.xlabel('Easting',fontsize=20)
plt.colorbar(filled_contours)

# Save and show figure
plt.savefig('../mps358_plot_res_ud_qkappa.png')