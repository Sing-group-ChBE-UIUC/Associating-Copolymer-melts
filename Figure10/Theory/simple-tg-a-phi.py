import csv
import sys
import matplotlib.pyplot as plt
import numpy as np
import scipy.optimize as so
from scipy.interpolate import CubicSpline
from scipy.interpolate import PchipInterpolator
from scipy.interpolate import interp1d
argv=[]
if __name__ == '__main__':
        if len(sys.argv) < 2:
                print(f"Input filename: python [python.py] [filename]")
                exit(1)
        else :
                for i, arg in enumerate(sys.argv):
                        argv.append(arg)

#table = np.loadtxt("table.txt",skiprows=0)
#tgx = table[:,0]
#phigx = table[:,1]
for i in range(int(argv[1])): 
   data=np.loadtxt(argv[2+i],delimiter=',',skiprows=0)
   print(data)
   xx=data[:,0]**2
#   yy=data[:,1]
   lenx = len(xx) 
   ysm = []
   ysd = [] 
#   if i ==0 : 
   yy0=data[:,1]
   plt.plot(xx,yy0,'s',markerfacecolor='none',mew=3,color='red',markersize=10,label='perm')
   yy=data[:,2]
   plt.plot(xx,yy,'^',markerfacecolor='none',mew=3,color='black',markersize=10,label=r'$\tilde{\epsilon}_{ss}=2.0$')
#   elif i ==0: 
#   elif i ==0: 
   yy1=data[:,3]
   plt.plot(xx,yy1,'D',markerfacecolor='none',mew=3,color='blue',markersize=10,label=r'$\tilde{\epsilon}_{ss}=3.0$')
      #plt.plot(xx,yn,'kx',markersize=10,label=r'$f_{s}=0.25,\mathrm{unpinned},LJ$')
#plt.xlim(0,10)
#plt.ylim(0,5)
#plt.xscale('log')
plt.tick_params(axis='x',width=1.5,which='major', length=8,direction='in', labelsize=20)
plt.tick_params(axis='x',width=1.5,which='minor', length=5,direction='in', labelsize=20)
plt.tick_params(axis='y',width=1.5,which='major', length=8,direction='in', labelsize=20)
plt.tick_params(axis='y',width=1.5,which='minor', length=5,direction='in', labelsize=20)
ax = plt.gca()
ax.spines['bottom'].set_linewidth(2)
ax.spines['left'].set_linewidth(2)
ax.spines['top'].set_linewidth(2)
ax.spines['right'].set_linewidth(2)
plt.legend(fontsize=15,loc='best',frameon=False)
plt.xticks(fontsize=25)
plt.yticks(fontsize=25)
#plt.xlabel(r'$\tilde{k}_{s}$',fontsize=25)
plt.xlabel(r'$\langle\Delta\tilde{r}^{2}_{s}\rangle$',fontsize=30)
#plt.ylabel(r'${{\tilde{T}}_g}$',fontsize=25)
plt.ylabel(r'${{\Phi}_g}$',fontsize=30)
#plt.xlim(40,1e5)
plt.ylim(0.58,0.62)
plt.xscale('log')
plt.savefig("test.png",bbox_inches='tight')

