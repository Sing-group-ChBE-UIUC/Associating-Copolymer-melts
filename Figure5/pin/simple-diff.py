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
    return t-xx*b
for i in range(int(argv[1])): 
   data=np.loadtxt(argv[2+i],skiprows=0)   
   xx=data[:,0]
   yy=data[:,1:]
   ym = np.mean(yy,axis=1) 
   ystd = np.std(yy,axis=1) 
   for j in range(yy.shape[1]): 
    ycol = yy[:,j]
    if np.max(ycol) > 1e4: 
     mask = ycol<1e4
     mask1 = ycol>1e4
     xtl = xx[mask][0]
     ytl = ycol[mask][0]
     xth = xx[mask1][0]
     yth = ycol[mask1][0]
     xg = (xtl*(yth-1e4)+xth*(1e4-ytl))/(yth-ytl) 
     print(1/xg) 
#   params,cv = so.curve_fit(monoExp,xx,np.log(yy),maxfev=5000)
#   t = params[0]
#   b = params[1]
#   xxt = np.linspace(np.min(xx),np.max(xx),500)
#   plt.plot(xxt,monoExp(xxt,t),'r--')
   if i==0: 
#      plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'r--')
      plt.errorbar(xx, ym, yerr=ystd, fmt='rs', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label='perm')
   if i==1: 
#      plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'k--')
      plt.errorbar(xx, ym, yerr=ystd, fmt='k^', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label=r'$\tilde{\epsilon}_{ss}=2$')
   if i==2: 
#      plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'g--')
      plt.errorbar(xx, ym, yerr=ystd, fmt='go', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label=r'$\tilde{\epsilon}_{ss}=3$')     # plt.plot(xx, yy,'gs',markeredgewidth=2, markersize=10, markerfacecolor='none',label='${\mu}=3$')
   if i==3: 
#      plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'r--')
      plt.errorbar(xx, ym, yerr=ystd, fmt='rs', capsize=5,markeredgewidth=2, markersize=10,label='perm')
   if i==4: 
#      plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'k--')
      plt.errorbar(xx, ym, yerr=ystd, fmt='k^', capsize=5,markeredgewidth=2, markersize=10,label=r'$\tilde{\epsilon}_{ss}=2$')
   if i==5: 
#      plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'g--')
      plt.errorbar(xx, ym, yerr=ystd, fmt='go', capsize=5,markeredgewidth=2, markersize=10,label=r'$\tilde{\epsilon}_{ss}=3$')     # plt.plot(xx, yy,'gs',markeredgewidth=2, markersize=10, markerfacecolor='none',label='${\mu}=3$')
   if i==14: 
#      plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'b--')
      ystd= data[:,2]
      plt.errorbar(xx, yy, yerr=ystd, fmt='bD', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label=r'$\tilde{\epsilon}_{ss}=3.44$')    #  plt.plot(xx, yy,'k^',markeredgewidth=2, markersize=10, markerfacecolor='none',label='${\mu}=4$')
   if i==15: 
#      plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'--')
      ystd= data[:,2]
      plt.errorbar(xx, yy, yerr=ystd, fmt='D',color='#ff7f0e', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label=r'$\tilde{\epsilon}_{ss}=2.5$')
   if i==11: 
      plt.plot(xxt,monoExp(xxt,t,b),'b--')
      plt.errorbar(xx, yy, yerr=ystd, fmt='b^', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none')
   if i==15: 
      plt.plot(xxt,monoExp(xxt,t,b),'g--')
      plt.errorbar(xx, yy, yerr=ystd, fmt='g^', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none')
   if i==16: 
      plt.plot(xxt,monoExp(xxt,t,b),'r--')
      plt.errorbar(xx, yy, yerr=ystd, fmt='ro', capsize=5, markersize=10)
   if i==17: 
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
plt.axhline(y=1e4,color='k',linestyle='--') 
plt.tick_params(axis='x',width=1.5,which='major', length=8,direction='in', labelsize=20)
plt.tick_params(axis='x',width=1.5,which='minor', length=5,direction='in', labelsize=20)
plt.tick_params(axis='y',width=1.5,which='major', length=8,direction='in', labelsize=20)
plt.tick_params(axis='y',width=1.5,which='minor', length=5,direction='in', labelsize=20)
ax = plt.gca()
ax.spines['bottom'].set_linewidth(2)
ax.spines['left'].set_linewidth(2)
ax.spines['top'].set_linewidth(2)
ax.spines['right'].set_linewidth(2)
#plt.legend(fontsize=15,frameon=False)
plt.xticks(fontsize=20)
plt.yticks(fontsize=20)
plt.xlabel(r'$1/\tilde{T}$',fontsize=25)
plt.ylabel(r'${{\tilde{\tau}}_{\alpha,K}}$',fontsize=25)
plt.xlim(1.2,1.7)
plt.ylim(1e2,1e5)
plt.yscale('log')
plt.savefig("test.png",bbox_inches='tight')

