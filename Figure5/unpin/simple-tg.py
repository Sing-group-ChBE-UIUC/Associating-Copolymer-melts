import csv
import sys
import matplotlib.pyplot as plt
import numpy as np
import scipy.optimize as so
from scipy.interpolate import CubicSpline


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
   data_sorted = data[data[:,0].argsort()]
   xx=data_sorted[:,0]
   yy=data_sorted[:,1]
   yy1=data_sorted[:,2]
   #x_new = np.linspace(np.min(xx),2.0,100) 
   #f = CubicSpline(xx, yy, extrapolate=True)
   #y_new = f(x_new) 
   if np.any((yy > 1e4) & (yy1 > 1e4)): 
    xtl = xx[yy>1e4][0]
    ytl = yy[yy>1e4][0]
    xth = xx[yy<1e4][-1]
    yth = yy[yy<1e4][-1]
    xtl1 = xx[yy1>1e4][0]
    ytl1 = yy1[yy1>1e4][0]
    xth1 = xx[yy1<1e4][-1]
    yth1 = yy1[yy1<1e4][-1]
   else: 
    x_new = np.linspace(np.min(xx),2.0,100)
    f = CubicSpline(xx, yy, extrapolate=True)
    y_new = f(x_new)
    xth = xx[yy<1e4][-1]
    yth = yy[yy<1e4][-1]
    xtl = x_new[y_new>1e4][0]
    ytl = y_new[y_new>1e4][0]
    f = CubicSpline(xx, yy1, extrapolate=True)
    y_new1 = f(x_new)
    xth1 = xx[yy1<1e4][-1]
    yth1 = yy1[yy1<1e4][-1]
    xtl1 = x_new[y_new1>1e4][0]
    ytl1 = y_new1[y_new1>1e4][0]
   #print(ytl,yth)
   xg = (xtl*(yth-1e4)+xth*(1e4-ytl))/(yth-ytl) 
   xg1 = (xtl1*(yth1-1e4)+xth1*(1e4-ytl1))/(yth1-ytl1) 
   print(1/xg,1/xg1) 
   params,cv = so.curve_fit(monoExp,xx,np.log(yy),maxfev=5000)
   t = params[0]
   b = params[1]
   xxt = np.linspace(np.min(xx),np.max(xx),500)
#   plt.plot(xxt,monoExp(xxt,t),'r--')
   if i==0: 
#      plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'r--')
      ystd= data[:,2]
      plt.errorbar(xx, yy, yerr=ystd, fmt='rs', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label='perm')
   if i==1: 
#      plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'k--')
      ystd= data[:,2]
      plt.errorbar(xx, yy, yerr=ystd, fmt='k^', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label='${\mu}_{ss}=2$') 
   if i==2: 
#      plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'g--')
      ystd= data[:,2]
      plt.errorbar(xx, yy, yerr=ystd, fmt='go', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label='${\mu}_{ss}=3$')
     # plt.plot(xx, yy,'gs',markeredgewidth=2, markersize=10, markerfacecolor='none',label='${\mu}=3$')
   if i==3: 
#      plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'b--')
      ystd= data[:,2]
      plt.errorbar(xx, yy, yerr=ystd, fmt='bD', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label='${\mu}_{ss}=3.44$')
    #  plt.plot(xx, yy,'k^',markeredgewidth=2, markersize=10, markerfacecolor='none',label='${\mu}=4$')
   if i==4: 
#      plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'--')
      ystd= data[:,2]
      plt.errorbar(xx, yy, yerr=ystd, fmt='D',color='#ff7f0e', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label='${\mu}_{ss}=2.5$')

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
plt.legend(fontsize=15,frameon=False)
plt.xticks(fontsize=20)
plt.yticks(fontsize=20)
plt.xlabel(r'$1/\tilde{T}$',fontsize=25)
plt.ylabel(r'${{\tilde{\tau}}_{\alpha}}$',fontsize=25)
#plt.xlim(40,1e5)
#plt.ylim(1e-6,1e-3)
plt.yscale('log')
plt.savefig("test.png",bbox_inches='tight')

