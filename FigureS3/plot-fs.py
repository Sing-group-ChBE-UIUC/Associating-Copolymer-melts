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

def monoExp(xx,t1,b):
    return  b*xx**t1

for i in range(int(argv[1])): 
   data=np.loadtxt(argv[2+i],skiprows=0)
   xx=data[:,0]
   yn=data[:,1]
   yn_s=data[:,2]
   params,cv = so.curve_fit(monoExp,xx,(yn))
   t1 = params[0]
   b = params[1]
   print (f"{t1} {b}")
   if i ==0: 
      plt.errorbar(xx,yn,yerr=yn_s,fmt='o',markersize=10,capsize=5,color='black',markerfacecolor='black') 
      plt.plot(xx,((monoExp(xx,t1,b))),'k--',label=rf'$\tilde{{k}}^*={b:.2f}f_{{s}}^{{{t1:.2f}}}$')
   elif i ==1: 
      plt.errorbar(xx,yn,yerr=yn_s,fmt='o',markersize=10,capsize=5,color='red',markerfacecolor='red',label=r'$f_{s}=0.2$') 
      plt.plot(xx,((monoExp(xx,t1,b))),'r--',label=rf'$\tilde{{k}}^*={b:.2f}\tilde{{\epsilon}}_{{ss}}^{{{t1:.2f}}}$')
     # plt.plot(xx,((monoExp(xx,t1,b))),'r--')
   elif i ==-1: 
      plt.errorbar(xx,yn,yerr=yn_s,fmt='s',markersize=10,capsize=5,color='black',markerfacecolor='white',label=r'${\epsilon}_{ss}=2.0$')
      plt.errorbar(xx,ys,yerr=ys_s,fmt='s',markersize=10,capsize=5,color='black')
      plt.plot(xx,yn,'-',color='black')
      plt.plot(xx,ys,'--',color='black')
   elif i==2: 
      plt.errorbar(xx,yn,yerr=yn_s,fmt='^',markersize=10,capsize=5,color='black',markerfacecolor='white',label=r'${\epsilon}_{ss}=2.5$')
      plt.errorbar(xx,ys,yerr=ys_s,fmt='^',markersize=10,capsize=5,color='black')
      plt.plot(xx,yn,'-',color='black')
      plt.plot(xx,ys,'--',color='black')
   elif i==3: 
      plt.errorbar(xx,yn,yerr=yn_s,fmt='D',markersize=10,capsize=5,color='black',markerfacecolor='white',label=r'${\epsilon}_{ss}=3.0$')
      plt.errorbar(xx,ys,yerr=ys_s,fmt='D',markersize=10,capsize=5,color='black')
      plt.plot(xx,yn,'-',color='black')
      plt.plot(xx,ys,'--',color='black')
   elif i==6: 
      plt.plot(xx,yy,'bx',lw=3,markersize=10,mew=3,label=r'$\mathrm{perm},\mathrm{theory}$')
   elif i==5: 
      plt.errorbar(xx,yy,yerr=[yy-ym,yM-yy],fmt='D',markersize=10,markerfacecolor='none',markeredgewidth=2,capsize=5,color='black',label='perm') 
   elif i==4: 
      plt.errorbar(xx,yy,yerr=[yy-ym,yM-yy],fmt='D',markersize=10,markerfacecolor='none',markeredgewidth=2,capsize=5,color='black',label=r'${\epsilon}_{ss}=2.0$') 
     # plt.errorbar(xx,yy,yerr=yd,fmt='o',markersize=10,capsize=5,label=r'$perm$')
 #plt.xlim(0,1.6)
#plt.ylim(1e2,1e10)
#plt.tick_params(axis='x', direction='in',which='both', labelsize=20)
#plt.tick_params(axis='y', direction='in',which='both', labelsize=20)
plt.tick_params(axis='x',width=1.5,which='major', length=8,direction='in', labelsize=25)
plt.tick_params(axis='x',width=1.5,which='minor', length=5,direction='in', labelsize=25)
plt.tick_params(axis='y',width=1.5,which='major', length=8,direction='in', labelsize=25)
plt.tick_params(axis='y',width=1.5,which='minor', length=5,direction='in', labelsize=25)
ax = plt.gca()
ax.figure.set_size_inches(8, 6)
ax.spines['bottom'].set_linewidth(2)
ax.spines['left'].set_linewidth(2)
ax.spines['top'].set_linewidth(2)
ax.spines['right'].set_linewidth(2)
plt.legend(fontsize=25, frameon=False,edgecolor='black')
plt.xscale('log',base=2)
plt.yscale('log',base=2)
plt.ylim(0.5,2.5)
plt.xlim(0.05,0.5)
plt.xlabel(r'$f_{s}$',fontsize=35)
plt.ylabel(r'${\tilde{k}^{*}}$',fontsize=35)
plt.tight_layout()
plt.savefig("test.png")
