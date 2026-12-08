import csv
import sys
import matplotlib.pyplot as plt
import numpy as np
import scipy.optimize as so

argv=[]
if __name__ == '__main__':
        if len(sys.argv) < 2:
                print(f"Input filename: python [python.py] [filename]")
                exit(1)
        else :
                for i, arg in enumerate(sys.argv):
                        argv.append(arg)


for i in range(int(argv[1])): 
   data=np.loadtxt(argv[2+i],skiprows=0)
   xx=data[:,0]
   yy=data[:,1:]
   ysm = np.mean(yy,axis=1) 
   ysd = np.std(yy,axis=1) 
  # yy1=data[:,2]
#   if i ==1 : 
#      plt.errorbar(xx,ysm,yerr=ysd,fmt='o',markerfacecolor='none',mew=3,capsize=5,color='red',markersize=10,label=r'$f_{s}=0.1,\mathrm{unpinned}$')
#   elif i ==0: 
#      print(ysd)
#      plt.errorbar(xx,ysm,yerr=ysd,fmt='o',markerfacecolor='none',mew=3,capsize=5,color='black',markersize=10,label=r'$f_{s}=0.1,\mathrm{pinned}$')
   if i ==1 : 
      plt.errorbar(xx,ysm/ysm[0],yerr=ysd/ysm[0],fmt='o',markerfacecolor='none',mew=3,capsize=5,color='blue',markersize=10,label=r'$\mathrm{soft\ LJ}$')
   if i ==0: 
      plt.errorbar(xx,ysm/ysm[0],yerr=ysd/ysm[0],fmt='o',markerfacecolor='none',mew=3,capsize=5,color='red',markersize=10,label=r'$\mathrm{hard\ LJ}$')  # if i ==0: 
  #    plt.errorbar(xx,ysm/ysm[0],yerr=ysd/ysm[0],fmt='s',markerfacecolor='none',mew=3,capsize=5,color='red',markersize=10,label='perm')
#      plt.plot(xx,yy,'rs',markersize=10)
  # if i ==1: 
  #    plt.errorbar(xx,ysm/ysm[0],yerr=ysd/ysm[0],fmt='^',markerfacecolor='none',mew=3,capsize=5,color='black',markersize=10,label=r'$\tilde{\epsilon}_{ss}=2.0$')
#      plt.plot(xx,yy,'k^',markersize=10)
   if i ==2: 
      plt.plot(xx,yy/yy[0],'ro-',markersize=10,label=r'$\mathrm{theory},\alpha_V=8\times10^{-4}(K^{-1})$')
   if i ==3: 
      plt.plot(xx,yy/yy[0],'bo-',markersize=10,label=r'$\mathrm{theory},\alpha_V=6.5\times10^{-4}(K^{-1})$')     # plt.plot(xx,yy/yy[0],'ko-',markersize=10,label=r'$\mathrm{theory},\tau_{\alpha}=10^{14}\tau_0 $')
#   if i ==2: 
#      plt.plot(xx,yy,'ro',markersize=10)
#   if i ==3: 
#      plt.plot(xx,yy,'bD',markersize=10)
#,label=r'$f_{s}=0.1,\mathrm{theory}$')
#   elif i ==3: 
#      plt.plot(xx,yn,'kx',markersize=10,label=r'$f_{s}=0.25,\mathrm{unpinned},LJ$')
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
plt.legend(fontsize=15,frameon=False)
plt.xticks(fontsize=20)
plt.yticks(fontsize=20)
#plt.xlabel(r'${\mu}_{ss}$',fontsize=25)
#plt.ylabel(r'${{\tilde{T}}_g}$',fontsize=25)
plt.xlabel(r'${\tilde{\epsilon}_{ss}}$',fontsize=25)
plt.ylabel(r'${\tilde{T}_{g}/\tilde{T}_{g}(\tilde{\epsilon}_{ss}=0)}$',fontsize=25)
plt.xlim(-0.1,3.5)
plt.ylim(0.93,1.05)
#plt.xscale('log')
plt.savefig("test.png",bbox_inches='tight')

