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
p0 = 2
def monoExp(xx,t,b):
    return t + b*xx
for i in range(int(argv[1])): 
   data=np.loadtxt(argv[2+i],skiprows=0)   
   xx=data[:,0]
   yy=data[:,1]
   ystd= data[:,2]
#   plt.plot(xxt,monoExp(xxt,t),'r--')
   params,cv = so.curve_fit(monoExp,np.log(xx),np.log(yy))
   t = params[0]
   b = params[1]
   if i==0: 
      plt.plot(xx,np.exp(monoExp(np.log(xx),t,b)),'r--',label=rf'fit, $(\langle\Delta\tilde{{r}}^2_{{s}}\rangle)^{{{b:.2f}}}$')
      print(b)
      plt.errorbar(xx, yy, yerr=ystd, fmt='rs', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label='perm')
      print(t,b)
   if i==1: 
#      plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'k--')
      plt.errorbar(xx, yy, yerr=ystd, fmt='k^', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label=r'$\tilde{\epsilon}_{ss}=2.0$') 
      print(t,b)
   if i==2: 
      plt.errorbar(xx, yy, yerr=ystd, fmt='go', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label=r'$\tilde{\epsilon}_{ss}=2.5$')    #  plt.plot(xx,yy,'go',markersize=10, markerfacecolor='none',label=r'$\epsilon_{ss}=2.5$')  #    ystd= data[:,2]#      plt.errorbar(xx, yy, yerr=ystd, fmt='go', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label=r'$\tilde{\epsilon}_{ss}=3$')     # plt.plot(xx, yy,'gs',markeredgewidth=2, markersize=10, markerfacecolor='none',label='${\mu}=3$')
      print(t,b)
   if i==3: 
      plt.plot(xx,np.exp(monoExp(np.log(xx),t,b)),'b--',label=rf'fit, $(\langle\Delta\tilde{{r}}^2_{{s}}\rangle)^{{{b:.2f}}}$')
      print(t,b)
      plt.errorbar(xx, yy, yerr=ystd, fmt='bD', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label=r'$\tilde{\epsilon}_{ss}=3.0$')    #  plt.plot(xx,yy,'bD',markersize=10, markerfacecolor='none',label=r'$\epsilon_{ss}=3.0$') 
#      plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'b--')
#      ystd= data[:,2]
 #     plt.errorbar(xx, yy, yerr=ystd, fmt='bD', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label=r'$\tilde{\epsilon}_{ss}=3.44$')    #  plt.plot(xx, yy,'k^',markeredgewidth=2, markersize=10, markerfacecolor='none',label='${\mu}=4$')
   if i==4: 
   #   plt.plot(xx,yy,'D',color='#ff7f0e',markersize=10, markerfacecolor='none',label=r'$\mathrm{perm},\tilde{k}_{s}=0$') #      plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'--')
      ystd= data[:,2]
      plt.errorbar(xx, yy, yerr=ystd, fmt='D',color='#ff7f0e', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label=r'$\tilde{k}_{s}=0$')
   if i==11: 
      plt.plot(xxt,monoExp(xxt,t,b),'b--')
      plt.errorbar(xx, yy, yerr=ystd, fmt='b^', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none')
   if i==5: 
      plt.plot(xxt,monoExp(xxt,t,b),'g--')
      plt.errorbar(xx, yy, yerr=ystd, fmt='g^', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none')
   if i==6: 
      plt.plot(xxt,monoExp(xxt,t,b),'r--')
      plt.errorbar(xx, yy, yerr=ystd, fmt='ro', capsize=5, markersize=10)
   if i==7: 
      plt.plot(xxt,monoExp(xxt,t,b),'b--')
      plt.errorbar(xx, yy, yerr=ystd, fmt='bo', capsize=5, markersize=10)
   if i==8: 
      plt.plot(xxt,monoExp(xxt,t,b),'g--')
      plt.errorbar(xx, yy, yerr=ystd, fmt='go', capsize=5, markersize=10)
   if i==9: 
      plt.plot(xxt,monoExp(xxt,t,b),'r--')
      plt.errorbar(xx, yy, yerr=ystd, fmt='r*', capsize=5, markersize=15)
   if i==10: 
      plt.plot(xxt,monoExp(xxt,t,b),'b--')
      plt.errorbar(xx, yy, yerr=ystd, fmt='b*', capsize=5, markersize=15)
   if i==11: 
      plt.plot(xxt,monoExp(xxt,t,b),'g--')
      plt.errorbar(xx, yy, yerr=ystd, fmt='g*', capsize=5, markersize=15)
#plt.xscale('log')
#plt.legend(frameon=True,edgecolor='black',loc='best',fontsize=15)
plt.tick_params(axis='x',width=1.5,which='major', length=8,direction='in', labelsize=20)
plt.tick_params(axis='x',width=1.5,which='minor', length=5,direction='in', labelsize=20)
plt.tick_params(axis='y',width=1.5,which='major', length=8,direction='in', labelsize=20)
plt.tick_params(axis='y',width=1.5,which='minor', length=5,direction='in', labelsize=20)
ax = plt.gca()
ax.spines['bottom'].set_linewidth(2)
ax.spines['left'].set_linewidth(2)
ax.spines['top'].set_linewidth(2)
ax.spines['right'].set_linewidth(2)
plt.legend(loc='best',fontsize=12,frameon=False)
plt.xticks(fontsize=20)
plt.yticks(fontsize=20)
plt.xlabel(r'$\left\langle\Delta\tilde{r}^{2}_{s}\right\rangle$',fontsize=25)
plt.ylabel(r'${{\tilde{\tau}}_\mathrm{\alpha,K}}$',fontsize=25)
#plt.xlim(1.0,1.7)
plt.ylim(1e2,1e5)
plt.yscale('log')
plt.xscale('log')
plt.savefig("test.png",bbox_inches='tight')

