# -*- coding: utf-8 -*-
"""
Created on Wed Dec 14 04:59:34 2022

@author: John
"""

import matplotlib.pyplot as plt
import numpy as np
import pickle
"""
Create Your Own Lattice Boltzmann Simulation (With Python)
Philip Mocz (2020) Princeton Univeristy, @PMocz
Simulate flow past cylinder
for an isothermal fluid
"""



def main():
    """ Lattice Boltzmann Simulation """
	
	# Simulation parameters
    Nx                     = 400    # resolution x-dir
    Ny                     = 100    # resolution y-dir
    rho0                   = 100  # average density
    tau                    = 0.8  # collision timescale
    Nt                     = 10000   # number of timesteps
    plotRealTime = True # switch on for plotting as the simulation goes along
	
	# Lattice speeds / weights
    NL = 9
    idxs = np.arange(NL)
    cxs = np.array([0, 0, 1, 1, 1, 0,-1,-1,-1])
    cys = np.array([0, 1, 1, 0,-1,-1,-1, 0, 1])
    weights = np.array([4/9,1/9,1/36,1/9,1/36,1/9,1/36,1/9,1/36]) # sums to 1
	
	# Initial Conditions
    F = np.ones((Ny,Nx,NL)) #* rho0 / NL
    np.random.seed(42)
    F += 0.01*np.random.randn(Ny,Nx,NL)
    X, Y = np.meshgrid(range(Nx), range(Ny))
    F[:,:,3] += 2 * (1+0.2*np.cos(2*np.pi*X/Nx*4))
    rho = np.sum(F,2)
    for i in idxs:
        F[:,:,i] *= rho0 / rho
	#Cylinder boundary
    X, Y = np.meshgrid(range(Nx), range(Ny))
    cylinder = (X - Nx/4)**2 + (Y - Ny/2)**2 < (Ny/6)**2

    with open('wing','rb') as f:
        cylinder = np.asarray(pickle.load(f))
    cylinder= np.flipud(cylinder.astype(bool))
    print(cylinder)
    # Prep figure
    fig = plt.figure(figsize=(4,2), dpi=80)
    count=0
	# Simulation Main Loop
    for it in range(Nt):
        print(it)
		
		# Drift
        for i, cx, cy in zip(idxs, cxs, cys):
            F[:,:,i] = np.roll(F[:,:,i], cx, axis=1)
            F[:,:,i] = np.roll(F[:,:,i], cy, axis=0)
		
		
		# Set reflective boundaries
        bndryF = F[cylinder,:]
        bndryF = bndryF[:,[0,5,6,7,8,1,2,3,4]]
        
        # Absobing boundarys
        F[:,-1,[6,7,8]] = F[:,-2,[6,7,8]]
        F[:,0,[2,3,4]] = F[:,1,[2,3,4]]
		
        # Calculate fluid variables
        rho = np.sum(F,2)
        ux  = np.sum(F*cxs,2) / rho
        uy  = np.sum(F*cys,2) / rho
		
		
		# Apply Collision
        Feq = np.zeros(F.shape)
        for i, cx, cy, w in zip(idxs, cxs, cys, weights):
            Feq[:,:,i] = rho * w * ( 1 + 3*(cx*ux+cy*uy)  + 9*(cx*ux+cy*uy)**2/2 - 3*(ux**2+uy**2)/2 )
		
        F += -(1.0/tau) * (F - Feq)
		
		# Apply boundary 
        F[cylinder,:] = bndryF
		
		
		# plot in real time - color 1/2 particles blue, other half red
        if (plotRealTime and (it % 25) == 0) or (it == Nt-1):
            plt.cla()
            fig=plt.figure(figsize=(8,2))
            ux[cylinder] = 0
            uy[cylinder] = 0
            vorticity = (np.roll(ux, -1, axis=0) - np.roll(ux, 1, axis=0)) - (np.roll(uy, -1, axis=1) - np.roll(uy, 1, axis=1))
            vorticity[cylinder] = np.nan
            vorticity = np.ma.array(vorticity, mask=cylinder)
            plt.imshow(np.sqrt(ux**2+uy**2))
            #plt.imshow(vorticity, cmap='bwr')
            plt.imshow(~cylinder, cmap='gray', alpha=0.3)
            plt.clim(-.1, .1)
            ax = plt.gca()
            ax.invert_yaxis()
            ax.get_xaxis().set_visible(False)
            ax.get_yaxis().set_visible(False)	
            ax.set_aspect('equal')
            plt.savefig(r'flow_map/latticeboltzmann{}.png'.format(count),dpi=300,bbox_inches='tight')
            #plt.pause(0.001)
            plt.show()
            plt.close()
        
        if (plotRealTime and (it % 25) == 0) or (it == Nt-1):
            plt.cla()
            fig = plt.figure(figsize=(8,2))
            ux[cylinder] = 0
            uy[cylinder] = 0
            vorticity = (np.roll(ux, -1, axis=0) - np.roll(ux, 1, axis=0)) - (np.roll(uy, -1, axis=1) - np.roll(uy, 1, axis=1))
            vorticity[cylinder] = np.nan
            vorticity = np.ma.array(vorticity, mask=cylinder)
            #plt.imshow(np.sqrt(ux**2+uy**2))
            plt.imshow(vorticity, cmap='bwr')
            plt.imshow(~cylinder, cmap='gray', alpha=0.3)
            plt.clim(-.1, .1)
            ax = plt.gca()
            ax.invert_yaxis()
            ax.get_xaxis().set_visible(False)
            ax.get_yaxis().set_visible(False)	
            ax.set_aspect('equal')
            plt.savefig(r'flow_map_vorticity/latticeboltzmann{}.png'.format(count),dpi=300,bbox_inches='tight')
            #plt.pause(0.001)
            plt.show()
            plt.close()
            
            count+=1
	# Save figure
        #plt.savefig(r'flow_map/latticeboltzmann{}.png'.format(it),dpi=240)
        #plt.show()
	    
    return 0



if __name__== "__main__":
  main()

