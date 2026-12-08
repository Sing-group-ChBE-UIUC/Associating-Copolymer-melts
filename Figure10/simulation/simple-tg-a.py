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
   data=np.loadtxt(argv[2+i],skiprows=0)
   xx=data[:,0]
   yy=data[:,1]
   lenx = len(xx) 
   ysm = []
   ysd = [] 
   if i<=10:
    for j in range(lenx):  
      table = np.loadtxt(f"table{i+1}.txt",skiprows=0)
      tgx = table[:,0]
      phigx = table[:,1]
      yy1=data[:,2]
      ksf = np.loadtxt(f"ks{i+1}.txt",skiprows=0)
      ksi = ksf[:,0] 
      ksj = ksf[:,1] 
      kss = []
      for t in xx: 
          mask = (ksi == t) 
          kss.append(ksj[mask])      
      kss = np.array(kss) 
      #print(tgx,phigx,yy,yy1)
      #cs = CubicSpline(tgx, phigx, extrapolate=True)
      #cs = PchipInterpolator(tgx, phigx, extrapolate=True)
      extrap_func = interp1d(tgx, phigx, kind='linear', fill_value="extrapolate")
      
      #yn = cs(yy[j])#,tgx,phigx) 
      #yn1 = cs(yy1[j])#,tgx,phigx) 
      yn = extrap_func(yy[j])#,tgx,phigx) 
      yn1 = extrap_func(yy1[j])#,tgx,phigx) 
      print(yn, yn1)
      ysp = [yn,yn1] 
      ysp = np.array(ysp)
      print(ysp.shape)
      ysma = np.mean(ysp)  
      ysda = np.std(ysp)
      ysm.append(ysma)   
      ysd.append(ysda)
   print(ysm)   
   yc =data[:,1:]
   yc_m = np.mean(yc,axis=1) 
   yc_s = np.std(yc,axis=1) 
   if i ==1 : 
      plt.errorbar(kss,yc_m,yerr=yc_s,fmt='^',markerfacecolor='none',mew=3,capsize=5,color='black',markersize=15,label=r'$\tilde{\epsilon}_{ss}=2.0$')
   elif i ==0: 
#      print(ysd)
      plt.errorbar(kss,yc_m,yerr=yc_s,fmt='s',markerfacecolor='none',mew=3,capsize=5,color='red',markersize=15,label='perm')
   elif i ==4: 
      plt.errorbar(kss,yc_m,yerr=yc_s,fmt='o',markerfacecolor='none',mew=3,capsize=5,color='green',markersize=10,label=r'$\tilde{\epsilon}_{ss}=2.5$')
     # plt.plot(xx,yy,'ko-',markersize=10,label=r'$f_{s}=0.1,\mathrm{theory}$')
   elif i ==3: 
      plt.errorbar(kss,yc_m,yerr=yc_s,fmt='D',markerfacecolor='none',mew=3,capsize=5,color='blue',markersize=15,label=r'$\tilde{\epsilon}_{ss}=3.0$')
      #plt.plot(xx,yn,'kx',markersize=10,label=r'$f_{s}=0.25,\mathrm{unpinned},LJ$')
#plt.xlim(0,10)
#plt.ylim(0,5)
#plt.xscale('log')
plt.tick_params(axis='x',width=1.5,which='major', length=8,direction='in', labelsize=30)
plt.tick_params(axis='x',width=1.5,which='minor', length=5,direction='in', labelsize=30)
plt.tick_params(axis='y',width=1.5,which='major', length=8,direction='in', labelsize=30)
plt.tick_params(axis='y',width=1.5,which='minor', length=5,direction='in', labelsize=30)
ax = plt.gca()
ax.spines['bottom'].set_linewidth(2)
ax.spines['left'].set_linewidth(2)
ax.spines['top'].set_linewidth(2)
ax.spines['right'].set_linewidth(2)
#plt.legend(fontsize=12,loc='best',frameon=False)
plt.xticks(fontsize=30)
plt.yticks(fontsize=30)
#plt.xlabel(r'$\tilde{k}_{s}$',fontsize=25)
plt.xlabel(r'$\langle\Delta\tilde{r}^{2}_{s}\rangle$',fontsize=35)
plt.ylabel(r'${{\tilde{T}}_g}$',fontsize=35)
#plt.ylabel(r'${{\Phi}_g}$',fontsize=25)
#plt.xlim(40,1e5)
#plt.ylim(0.48,0.52)
plt.xscale('log')
plt.savefig("test.png",bbox_inches='tight')

