# -*- coding: utf-8 -*-
"""
Created on Wed Dec 14 05:20:28 2022

@author: John
"""
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return -(x)**0.5+50
def g(x):
    return (x)**0.5+50

x=[i for i in range(0,400)]
y0=[f(i) for i in x]
y1=[g(i) for i in x]

plt.plot(x,y0)
plt.plot(x,y1)
plt.ylim(0,100)
plt.show()

x,y=np.meshgrid([0,1,2],[0,5,10])
shape=np.zeros((3,3))
#print(x,y)
for num1,i in enumerate(x):
    for num2,ii in enumerate(i):
        shape[num1][num2]=y[num1][num2]>=g(ii) and y[num1][num2]<=f(ii)
print(shape)       