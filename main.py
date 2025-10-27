import numpy as np

teta1 = np.radians(float(input("Masukkan teta1: ")))
teta2 = np.radians(float(input("Masukkan teta2: ")))
l1 = float(input("Masukkan l1: "))
l2 = float(input("Masukkan l2: "))

# Forward Kinematics
h0 = np.array([[np.cos(teta1),-np.sin(teta1),0],
               [np.sin(teta1), np.cos(teta1),0],
               [0,0,1]])
h1 = np.array([[1,0,l1],
               [0,1,0],
               [0,0,1]])
h2 = np.array([[np.cos(teta2),-np.sin(teta2),0],
               [np.sin(teta2), np.cos(teta2),0],
               [0,0,1]])
h3 = np.array([[1,0,l2],
               [0,1,0],
               [0,0,1]])

h4 = np.linalg.multi_dot([h0,h1,h2,h3]) 

x, y = h4[0,2], h4[1,2]
print(f"Koordinat Titik Akhir : ({x:.2f} , {y:.2f})")

# Inverse Kinematics
anotherTeta2 = np.arccos((x**2+y**2-l1**2-l2**2)/(2*l1*l2))
anotherTeta1 = np.arctan2(y,x) - (np.arctan2(l2*np.sin(anotherTeta2),l1+l2*np.cos(anotherTeta2)))

print(f"Sudut untuk merotasikan : ({np.degrees(anotherTeta1):.2f},{np.degrees(anotherTeta2):.2f})")