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

theta_base_min = np.deg2rad(0)
theta_base_max = np.deg2rad(360) #0 to 360 degrees

#number of points to be plotted
n = 10000

#storing points in lists
X_points = []
Y_points = []   
Z_points = []

#graphical setup
fig = plt.figure(figsize=(8,8))
ax = fig.add_subplot(111, projection='3d')

ax.set_xlim(-300, 300)
ax.set_ylim(-300, 300)
ax.set_zlim(-150, 350)
ax.set_box_aspect([1,1,1])

for i in range(n):
    #refreshin the plot for animation
    ax.cla()
    ax.set_xlim(-300, 300)
    ax.set_ylim(-300, 300)
    ax.set_zlim(-150, 350)
    ax.set_box_aspect([1,1,1])
    #generating random angles for joints
    thetaL1 = np.random.uniform(thetaL1_min, thetaL1_max)   
    thetaL2 = np.random.uniform(thetaL2_min, thetaL2_max)
    thetaL3 = np.random.uniform(thetaL3_min, thetaL3_max)
    theta_base = np.random.uniform(theta_base_min, theta_base_max)
    
    #FK in cartesian
    r1 = L1*np.cos(thetaL1) 
    z1 = L1*np.sin(thetaL1)

    r2 = r1 + L2*np.cos(thetaL1 + thetaL2)
    z2 = z1 + L2*np.sin(thetaL1 + thetaL2)

    r3 = r2 + L3*np.cos(thetaL1 + thetaL2 + thetaL3)
    z3 = z2 + L3*np.sin(thetaL1 + thetaL2 + thetaL3)

    #2d to 3d (cartesian to cylindrical)
    x0, y0, z0 = 0, 0, 0
    x1 = r1*np.cos(theta_base)
    y1 = r1*np.sin(theta_base)

    x2 = r2*np.cos(theta_base)
    y2 = r2*np.sin(theta_base)

    x3 = r3*np.cos(theta_base)
    y3 = r3*np.sin(theta_base)

    #storing points in lists
    X_points.append(x3)
    Y_points.append(y3)         
    Z_points.append(z3)

    #plotting the arm
    ax.plot([x0,x1],[y0,y1],[z0,z1])
    ax.plot([x1,x2],[y1,y2],[z1,z2])
    ax.plot([x2,x3],[y2,y3],[z2,z3])

    ax.scatter(X_points, Y_points, Z_points, s=5) #end effector pos
    plt.pause(0.0001)

plt.show()



##block to generate random points in 3D workspace
# #loop to generate random positions
# for i in range(n):
#     #generating random angles for joints
#     thetaL1 = np.random.uniform(thetaL1_min, thetaL1_max)
#     thetaL2 = np.random.uniform(thetaL2_min, thetaL2_max)       
#     thetaL3 = np.random.uniform(thetaL3_min, thetaL3_max)
#     theta_base = np.random.uniform(theta_base_min, theta_base_max)

#     #2d end effector pos
#     r = L1*np.cos(thetaL1) + L2*np.cos(thetaL1 + thetaL2) + L3*np.cos(thetaL1 + thetaL2 + thetaL3)
#     z = L1*np.sin(thetaL1) + L2*np.sin(thetaL1 + thetaL2) + L3*np.sin(thetaL1 + thetaL2 + thetaL3)

#     #2d to 3d (cartesian to cylindrical)
#     X = r*np.cos(theta_base)
#     Y = r*np.sin(theta_base)
#     Z = z

#     #appending points to lists
#     X_points.append(X)
#     Y_points.append(Y)  
#     Z_points.append(Z)

# #plotting
# fig = plt.figure(figsize=(8,8))
# ax = fig.add_subplot(111, projection='3d')

# ax.scatter(X_points, Y_points, Z_points, s=5)

# ax.set_xlabel("X")
# ax.set_ylabel("Y")
# ax.set_zlabel("Z")

# ax.set_box_aspect([1,1,1])
# plt.show()