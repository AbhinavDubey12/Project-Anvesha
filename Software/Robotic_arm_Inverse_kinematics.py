import numpy as np
import matplotlib.pyplot as plt
import mpl_toolkits.mplot3d as mplot3d

#link lenghts
base_height = 105
L1 = 140
L2 = 100

#joint limits
theta_base_min = np.deg2rad(0)
theta_base_max = np.deg2rad(360)
theta_L1_min = np.deg2rad(0)
theta_L1_max = np.deg2rad(135)
theta_L2_min = np.deg2rad(0)
theta_L2_max = np.deg2rad(135)

#input coordinates
x = float(input("Enter the x coordinate of the end effector: "))
y = float(input("Enter the y coordinate of the end effector: "))
z = float(input("Enter the z coordinate of the end effector: "))    

target = np.array([x,y,z])

theta_base = np.arctan2(y,x)

r = np.sqrt(x**2 + y**2)
z_plane = z - base_height

d = np.sqrt(r**2 + z_plane**2)

if d > L1 +L2:
    print("Target out of reach")
    exit()

cos_theta2 = (d**2 - L1**2 - L2**2) / (2 * L1 * L2)
theta_L2 = np.arccos(cos_theta2)

alpha = np.arctan2(z_plane,r)
beta = np.arctan2(L2*np.sin(theta_L2), L1+L2*np.cos(theta_L2))
theta_L1 = alpha - beta

if (theta_L1>theta_L1_max) or (theta_L1<theta_L1_min) or (theta_L2>theta_L2_max) or (theta_L2<theta_L2_min):
    print("Target out of reach")
    exit() 

print("Base angle:", np.degrees(theta_base))
print("Shoulder:", np.degrees(theta_L1))
print("Elbow:", np.degrees(theta_L2))

base_coords = np.array([0,0,0])
shoulder_coords = np.array([0,0,base_height])

horizontal_L1 = L1*np.cos(theta_L1)
vertical_L1 = L1*np.sin(theta_L1)

elbow_x = horizontal_L1*np.cos(theta_base)
elbow_y = horizontal_L1*np.sin(theta_base)
elbow_z = base_height + vertical_L1

elbow_coords = np.array([elbow_x, elbow_y, elbow_z])

theta_total = theta_L1 + theta_L2   

horizontal_L2 = L2*np.cos(theta_total)
vertical_L2 = L2*np.sin(theta_total)

wrist_x = elbow_x + horizontal_L2*np.cos(theta_base)    
wrist_y = elbow_y + horizontal_L2*np.sin(theta_base)
wrist_z = elbow_z + vertical_L2
wrist_coords = np.array([wrist_x, wrist_y, wrist_z])

print("calculated wrist coordinates:", wrist_coords)
