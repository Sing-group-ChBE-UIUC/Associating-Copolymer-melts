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
   if i<=1:
    for j in range(lenx):  
      if i==1 : 
         table = np.loadtxt(f"table{j+1}.txt",skiprows=0)
      elif i==0: 
         #table = np.loadtxt(f"table{j+1}-1.txt",skiprows=0)
         table = np.loadtxt(f"table1-1.txt",skiprows=0)
      tgx = table[:,0]
      phigx = table[:,1]
      yy1=data[:,2]
      #print(tgx,phigx,yy,yy1)
      #cs = CubicSpline(tgx, phigx, extrapolate=True)
      #cs = PchipInterpolator(tgx, phigx, extrapolate=True)
      extrap_func = interp1d(tgx, phigx, kind='linear', fill_value="extrapolate")
      
      #yn = cs(yy[j])#,tgx,phigx) 
      #yn1 = cs(yy1[j])#,tgx,phigx) 
      yn = extrap_func(yy[j])#,tgx,phigx) 
      yn1 = extrap_func(yy1[j])#,tgx,phigx) 
      if data.shape[1]>3: 
         yy2 = data[:,3] 
         yn2 = extrap_func(yy2[j])
         ysp = [yn,yn1,yn2] 
         print(ysp)
         ysp = np.array(ysp)
         ysma = np.mean(ysp)  
         ysda = np.std(ysp)
         ysm.append(ysma)   
         ysd.append(ysda)
      else: 
         ysp = [yn,yn1] 
         ysp = np.array(ysp)
         print(ysp.shape)
         ysma = np.mean(ysp)  
         ysda = np.std(ysp)
         ysm.append(ysma)   
         ysd.append(ysda)
   print(ysm)   
   if i ==1 : 
      plt.errorbar(xx,ysm/ysm[0],yerr=ysd/ysm[0],fmt='o',markerfacecolor='none',mew=3,capsize=5,color='blue',markersize=10,label=r'$\mathrm{soft\ LJ}$')
   elif i ==0: 
      plt.errorbar(xx,ysm/ysm[0],yerr=ysd/ysm[0],fmt='o',markerfacecolor='none',mew=3,capsize=5,color='red',markersize=10,label=r'$\mathrm{hard\ LJ}$')
   elif i ==2: 
      plt.plot(xx,yy/yy[0],'ro-',markersize=10,label=r'$\mathrm{theory}$')
   elif i ==3: 
      plt.plot(xx,yy/yy[0],'ko-',markersize=10,label=r'$\mathrm{theory},\tau_{\alpha}=10^{14}\tau_0 $')
   elif i ==4: 
      plt.errorbar(xx,ysm,yerr=ysd,fmt='o',markerfacecolor='none',mew=3,capsize=5,color='black',markersize=10,label=r'$f_{s}=0.1,\mathrm{pinned}$')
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
plt.legend(fontsize=15,loc='lower right',frameon=False)
plt.xticks(fontsize=20)
plt.yticks(fontsize=20)
plt.xlabel(r'$\tilde{\epsilon}_{ss}$',fontsize=25)
#plt.ylabel(r'${{\tilde{T}}_g}$',fontsize=25)
plt.ylabel(r'${{\Phi}_g}/{\Phi}_g(\tilde{\epsilon}_{ss}=0)$',fontsize=25)
plt.xlim(-0.1,3.5)
plt.ylim(0.985,1.035)
#plt.xscale('log')
plt.savefig("test.png",bbox_inches='tight')

