import csv
import sys
import matplotlib.pyplot as plt
import numpy as np
import scipy.optimize as so
from matplotlib.lines import Line2D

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
   data=np.loadtxt(argv[2+i],delimiter=',',skiprows=0)   
   xx=data[:,0]
   yy=data[:,1]
   print(xx,yy)
   params,cv = so.curve_fit(monoExp,xx,np.log(yy),maxfev=5000)
   t = params[0]
   b = params[1]
   xxt = np.linspace(np.min(xx),np.max(xx),500)
   ystd =0 
#   plt.plot(xxt,monoExp(xxt,t),'r--')
   if i==0: 
   #   plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'b--')
#      ystd= data[:,2]
      #plt.errorbar(xx, yy, yerr=ystd, fmt='bo', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label='perm')
      plt.plot(xx, yy, 'bo',markeredgewidth=2, markersize=10, markerfacecolor='none',label='perm')
   if i==1: 
#      plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'k--')
#      ystd= data[:,2]
      #plt.errorbar(xx, yy, yerr=ystd, fmt='bs', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label=r'$\tilde{{\epsilon}}_{ss}=2.0$')
      plt.plot(xx, yy,'bs',markeredgewidth=2, markersize=10, markerfacecolor='none',label=r'$\tilde{{\epsilon}}_{ss}=2.0$')
   if i==12: 
   #   plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'b--')
      ystd= data[:,2]
      plt.errorbar(xx, yy, yerr=ystd, fmt='b^', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label=r'$\tilde{{\epsilon}}_{ss}=3.0$')
     # plt.plot(xx, yy,'gs',markeredgewidth=2, markersize=10, markerfacecolor='none',label='${\mu}=3$')
   if i==2: 
   #   plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'r--')
#      ystd= data[:,2]
      #plt.errorbar(xx, yy, yerr=ystd, fmt='ro', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label='perm')    #  plt.plot(xx, yy,'k^',markeredgewidth=2, markersize=10, markerfacecolor='none',label='${\mu}=4$')
      plt.plot(xx, yy, 'ro',markeredgewidth=2, markersize=10, markerfacecolor='none',label='perm')    #  plt.plot(xx, yy,'k^',markeredgewidth=2, markersize=10, markerfacecolor='none',label='${\mu}=4$')
   if i==3: 
#      plt.plot(xxt,monoExp(xxt,t,b),'b--')
#      ystd= data[:,2]
      #plt.errorbar(xx, yy, yerr=ystd, fmt='rs', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none')
      plt.plot(xx, yy, 'rs',markeredgewidth=2, markersize=10, markerfacecolor='none')
   if i==5: 
   #   plt.plot(xxt,monoExp(xxt,t,b),'r--')
      ystd= data[:,2]
      plt.errorbar(xx, yy, yerr=ystd, fmt='r^', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none')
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
#plt.legend(fontsize=15,frameon=False)

# --- 2. Create Proxy Artists for the "Line" categories ---
# Even though you don't have lines in the graph, you can make line handles for the legend
#homopolymer_line = Line2D([0], [0], color='black', lw=1.5, label='homopolymer')
fs_01_line = Line2D([0], [0], color='blue', lw=1.5, label='perm')
fs_025_line = Line2D([0], [0], color='red', lw=1.5, label=r'$\tilde{\epsilon}_{ss} = 3.0$')
blank = Line2D([], [], linestyle='', label='')#color='red', lw=1.5, label='$f_s = 0.2$')

# --- 3. Create Proxy Artists for the "Marker" categories ---
# We use a neutral color (like dark red or black) just to show the shape
eps_0 = Line2D([0], [0], marker='o', color='w', markerfacecolor='none',mec='blue',mew=2, markersize=10, label=r'$\tilde{\epsilon}_{ss} = 0.0,\langle\Delta\tilde{r}^2_{s}\rangle = 0.0025$')#eps_3 = Line2D([0], [0], marker='s', color='w', markerfacecolor='firebrick', markersize=10, label=r'$\tilde{k}_{ss} = 100$')
eps_3 = Line2D([0], [0], marker='s', color='w', markerfacecolor='none',mec='blue',mew=2, markersize=10, label=r'$\tilde{\epsilon}_{ss} = 0.0,\langle\Delta\tilde{r}^2_{s}\rangle = 0.25$')
#eps_5 = Line2D([0], [0], marker='^', color='w', markerfacecolor='none',mec='blue',mew=2, markersize=10, label=r'$\mathrm{perm},\langle\Delta\tilde{r}^2_{s}\rangle = 1.7$')
# --- 4. Combine them into the legend ---
ep_0 = Line2D([0], [0], marker='o', color='w', markerfacecolor='none',mec='red',mew=2, markersize=10, label=r'$\tilde{\epsilon}_{ss} = 3.0,\langle\Delta\tilde{r}^2_{s}\rangle = 0.0025$')
#eps_3 = Line2D([0], [0], marker='s', color='w', markerfacecolor='firebrick', markersize=10, label=r'$\tilde{k}_{ss} = 100$')
ep_3 = Line2D([0], [0], marker='s', color='w', markerfacecolor='none',mec='red',mew=2, markersize=10, label=r'$\tilde{\epsilon}_{ss} = 3.0,\langle\Delta\tilde{r}^2_{s}\rangle = 0.25$')
#ep_5 = Line2D([0], [0], marker='^', color='w', markerfacecolor='none',mec='red',mew=2, markersize=10, label=r'$\tilde{\epsilon}_{ss} = 3.0,\langle\Delta\tilde{r}^2_{s}\rangle = 1.7$')
# You can pass all these handles as a list to plt.legend()
plt.legend(
    #handles=[fs_01_line, fs_025_line,blank,eps_0, eps_3, eps_5],
    #handles=[fs_01_line, fs_025_line,blank,eps_0, eps_3,eps_5],
    #handles=[eps_0, eps_3,eps_5,ep_0, ep_3,ep_5],
    handles=[eps_0, eps_3,ep_0,ep_3],
    loc='upper left', # Adjust location as needed
    ncol=1,           # Setting 2 columns makes it look like the right image
    frameon=False     # Removes the box around the legend if you want it exactly like the right image
    ,fontsize=12
)
plt.axhline(y=1e4,linestyle ='--',color='black',lw=2) 
plt.xticks(fontsize=20)
plt.yticks(fontsize=20)
#plt.xlabel(r'$1/\tilde{T}$',fontsize=25)
plt.xlabel(r'$\phi$',fontsize=25)
plt.ylabel(r'${{\tilde{\tau}}_\mathrm{\alpha,K}}$',fontsize=25)
#plt.xlim(1.2,1.8)
plt.ylim(1e2,1e6)
plt.yscale('log')
plt.savefig("test.png",bbox_inches='tight')

