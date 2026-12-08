import csv
import sys
import matplotlib.pyplot as plt
import numpy as np
import scipy.optimize as so
from matplotlib.legend_handler import HandlerTuple
import matplotlib.lines as mlines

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
   yy=data[:,1]
   params,cv = so.curve_fit(monoExp,xx,np.log(yy),maxfev=5000)
   t = params[0]
   b = params[1]
   xxt = np.linspace(np.min(xx),np.max(xx),500)
#   plt.plot(xxt,monoExp(xxt,t),'r--')
   if i==0: 
     # plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'r--')
      ystd= data[:,2]
      plt.errorbar(xx, yy, yerr=ystd, fmt='rs', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label='perm')
   if i==1: 
     # plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'k--')
      ystd= data[:,2]
      plt.errorbar(xx, yy, yerr=ystd, fmt='k^', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label=r'$\tilde{\epsilon}_{ss}=2$')
   if i==3: 
    #  plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'g--')
      ystd= data[:,2]
      plt.errorbar(xx, yy, yerr=ystd, fmt='go', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label=r'$\tilde{\epsilon}_{ss}=3$')     # plt.plot(xx, yy,'gs',markeredgewidth=2, markersize=10, markerfacecolor='none',label='${\mu}=3$')
   if i==4: 
    #  plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'b--')
      ystd= data[:,2]
      plt.errorbar(xx, yy, yerr=ystd, fmt='rs', capsize=5,markeredgewidth=2, markersize=10,label='perm')    #  plt.errorbar(xx, yy, yerr=ystd, fmt='bD', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label=r'$\tilde{\epsilon}_{ss}=3.44$')
    #  plt.plot(xx, yy,'k^',markeredgewidth=2, markersize=10, markerfacecolor='none',label='${\mu}=4$')
   if i==2: 
   #   plt.plot(xxt,np.exp(monoExp(xxt,t,b)),'--')
      ystd= data[:,2]
      plt.errorbar(xx, yy, yerr=ystd, fmt='D',color='orange',capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none',label=r'$\tilde{\epsilon}_{ss}=2.5$')
   if i==11: 
      plt.plot(xxt,monoExp(xxt,t,b),'b--')
      plt.errorbar(xx, yy, yerr=ystd, fmt='b^', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none')
   if i==5: 
      ystd= data[:,2]
      plt.errorbar(xx, yy, yerr=ystd, fmt='k^', capsize=5,markeredgewidth=2, markersize=10,label=r'$\tilde{\epsilon}_{ss}=2$')     # plt.plot(xxt,monoExp(xxt,t,b),'g--')
     # plt.errorbar(xx, yy, yerr=ystd, fmt='g^', capsize=5,markeredgewidth=2, markersize=10, markerfacecolor='none')
   if i==6: 
      ystd= data[:,2]
      plt.errorbar(xx, yy, yerr=ystd, fmt='D',color='orange',capsize=5,markeredgewidth=2, markersize=10,label=r'$\tilde{\epsilon}_{ss}=2.5$')      #plt.plot(xxt,monoExp(xxt,t,b),'r--')
      #plt.errorbar(xx, yy, yerr=ystd, fmt='ro', capsize=5, markersize=10)
   if i==7: 
      ystd= data[:,2]
      plt.errorbar(xx, yy, yerr=ystd, fmt='go', capsize=5,markeredgewidth=2, markersize=10,label=r'$\tilde{\epsilon}_{ss}=3$')     # plt.plot(xx, yy,'gs',markeredgewidth=2, markersize=10, markerfacecolor='none',label='${\mu}=3$')      #plt.plot(xxt,monoExp(xxt,t,b),'b--')
      #plt.errorbar(xx, yy, yerr=ystd, fmt='bo', capsize=5, markersize=10)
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
plt.axhline(y=1e4, color='k', linestyle='--', lw=2)
plt.tick_params(axis='x',width=1.5,which='major', length=8,direction='in', labelsize=20)
plt.tick_params(axis='x',width=1.5,which='minor', length=5,direction='in', labelsize=20)
plt.tick_params(axis='y',width=1.5,which='major', length=8,direction='in', labelsize=20)
plt.tick_params(axis='y',width=1.5,which='minor', length=5,direction='in', labelsize=20)
ax = plt.gca()
ax.spines['bottom'].set_linewidth(2)
ax.spines['left'].set_linewidth(2)
ax.spines['top'].set_linewidth(2)
ax.spines['right'].set_linewidth(2)
#plt.legend(fontsize=10,frameon=False)
# 1. Define your styles and labels
colors = ['red', 'black', 'orange', 'green']
markers = ['s', '^', 'D', 'o']
labels = [
    'perm', 
    r'$\tilde{\varepsilon}_{ss} = 2$', 
    r'$\tilde{\varepsilon}_{ss} = 2.5$', 
    r'$\tilde{\varepsilon}_{ss} = 3$'
]

# 2. Create "Unpin" handles (Solid Markers)
unpin_handles = [
    mlines.Line2D([], [], color=c, marker=m, linestyle='None', markersize=12) 
    for c, m in zip(colors, markers)
]

# 3. Create "Pin" handles (Hollow Markers)
# Note: To get the exact internal lines shown in your image (like the '1' inside the circle), 
# you would need custom SVG paths. Here we use standard hollow markers to match the layout.
pin_handles = [
    mlines.Line2D([], [], color=c, marker=m, markerfacecolor='white', 
                  markeredgecolor=c, markeredgewidth=2, linestyle='None', markersize=12) 
    for c, m in zip(colors, markers)
]

# 4. Combine handles into tuples so they appear side-by-side
combined_handles = list(zip(unpin_handles, pin_handles))

# 5. Create the Legend using HandlerTuple
legend = ax.legend(
    combined_handles, 
    labels, 
    handler_map={tuple: HandlerTuple(ndivide=None, pad=1.5)}, # pad controls space between the two markers
    loc='lower right', 
    frameon=False,      # Removes the border box
    handlelength=4,     # Ensures there is enough width for both markers
    fontsize=12
)

# 6. Add "Unpin" and "Pin" Headers manually
# 3. GET THE LEGEND'S EXACT BOUNDING BOX
ax.figure.canvas.draw()
# This gets the box in display pixels
legend_box = legend.get_window_extent() 

# Convert the pixel coordinates back into Axes coordinates (the 0.0 to 1.0 scale)
legend_box_axes = legend_box.transformed(ax.transAxes.inverted())

# 4. PINPOINT THE TEXT AUTOMATICALLY
# legend_box_axes.x0 = left edge of the legend
# legend_box_axes.y1 = top edge of the legend
# legend_box_axes.width = total width of the legend

# Calculate the exact X positions for the two columns
left_col_x = legend_box_axes.x0 + (legend_box_axes.width * 0.15) 
right_col_x = legend_box_axes.x0 + (legend_box_axes.width * 0.40) 

# Set the Y position just slightly above the top edge of the legend
header_y = legend_box_axes.y1 +  0.02 
# Draw the text at these mathematically exact locations
ax.text(left_col_x, header_y, "Unpin", transform=ax.transAxes, fontsize=12, ha='center',va='bottom')
ax.text(right_col_x, header_y, "Pin", transform=ax.transAxes, fontsize=12, ha='center',va='bottom')
plt.xticks(fontsize=20)
plt.yticks(fontsize=20)
plt.xlabel(r'$1/\tilde{T}$',fontsize=25)
plt.ylabel(r'${{\tilde{\tau}}_{\alpha,K}}$',fontsize=25)
#plt.xlim(40,1e5)
plt.ylim(1e1,1e5)
plt.yscale('log')
plt.savefig("test.png",bbox_inches='tight')

