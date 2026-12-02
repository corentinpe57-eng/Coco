import matplotlib.pyplot as plt 
import numpy as np 

def f(x,y):
	return np.cos(x) + np.sin(y)**2 

x = np.linspace(-1,1,25)
y = np.linspace(-1,1,25)
X,Y = np.meshgrid(x,y)
Z = f(X,Y) 

Fig, ax = plt.subplots(subplot_kw = {"projection" : "3d"})

ax.plot(X,Y,Z)
ax.grid() 

