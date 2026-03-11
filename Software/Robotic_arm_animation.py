import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D #for 3D plotting 

#link lenthgs
L1 = 125
L2 = 125
L3 = 50

#angle limits of each link
thetaL1_min = np.deg2rad(0)
thetaL1_max = np.deg2rad(135) #0 to 135 degrees

thetaL2_min = np.deg2rad(30)
thetaL2_max = np.deg2rad(150) #30 to 150 degrees

thetaL3_min = np.deg2rad(0)
thetaL3_max = np.deg2rad(180) #0 to 180 degrees

#number of points to be plotted
n = 10000

#forward kinematics
def fwd_kinematics(thetaL1, thetaL2, thetaL3):
    x = L1*np.cos(thetaL1) + L2*np.cos(thetaL1 + thetaL2) + L3*np.cos(thetaL1 + thetaL2 + thetaL3)
    y = L1*np.sin(thetaL1) + L2*np.sin(thetaL1 + thetaL2) + L3*np.sin(thetaL1 + thetaL2 + thetaL3)
    return x, y

#generate random angles within limits
thetaL1 = np.random.uniform(thetaL1_min, thetaL1_max, n)
thetaL2 = np.random.uniform(thetaL2_min, thetaL2_max, n)
thetaL3 = np.random.uniform(thetaL3_min, thetaL3_max, n)    

x, y = fwd_kinematics(thetaL1, thetaL2, thetaL3)

#plotting
plt.figure(figsize=(6,6))
plt.xlim(-350, 500)
plt.ylim(-350, 500)
plt.gca().set_aspect("equal", "box")
plt.grid(True)

# store points
workspace_x = []
workspace_y = []

for i in range(n):

    # generate one random configuration
    theta1 = np.random.uniform(thetaL1_min, thetaL1_max)
    theta2 = np.random.uniform(thetaL2_min, thetaL2_max)
    theta3 = np.random.uniform(thetaL3_min, thetaL3_max)

    # compute joint positions
    x0, y0 = 0,0

    x1 = L1 * np.cos(theta1)
    y1 = L1 * np.sin(theta1)

    x2 = x1 + L2 * np.cos(theta1 + theta2)
    y2 = y1 + L2 * np.sin(theta1 + theta2)

    x3 = x2 + L3 * np.cos(theta1 + theta2 + theta3)
    y3 = y2 + L3 * np.sin(theta1 + theta2 + theta3)

    # store endpoint
    workspace_x.append(x3)
    workspace_y.append(y3)

    # clear only arm (not points)
    plt.cla()

    plt.xlim(-350, 500)
    plt.ylim(-350, 500)
    plt.gca().set_aspect("equal", "box")
    plt.grid(True)

    # draw arm
    plt.plot([x0, x1], [y0, y1])
    plt.plot([x1, x2], [y1, y2])
    plt.plot([x2, x3], [y2, y3])

    # draw accumulated points
    plt.scatter(workspace_x, workspace_y)

    plt.pause(0.00001)

plt.show()