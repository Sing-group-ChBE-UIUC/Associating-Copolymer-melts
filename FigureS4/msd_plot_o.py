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

#kuhntime = np.loadtxt('kuhnt') 
#print(kuhntime)

for l in range(2,int(argv[1])+2):
	x=[]
	y=[]
### read txt file ####
	f = open(argv[l], "r")
	s = argv[l].replace(".txt", "")
	reader = csv.reader(f, delimiter='\t') 
	i=0
	for row in reader : 
		if i > 0:
			if l == 1: 
			#	if (float(row[1])>=0): 
				x.append(float(row[0]))
				y.append(float(row[1]))
			else : 
			#	if (float(row[1])>=0):
				x.append(float(row[0]))
			#	y.append(float(row[2]))
				y.append(float(row[1]))
		i=i+1

### plot ###
	xx=np.array(x)
	xx-=xx[0]
#	xx /= kuhntime[l-2]
	yy=np.array(y)
#	xx=xx/100
#	xx[0]=xx[0]+0.1
	lenxx=xx.shape[0]
#	kxx=np.concatenate((xx[100::],xx[(lenxx-101):-1]),axis=0)
#	kyy=np.concatenate((yy[100::],yy[(lenxx-101):-1]),axis=0)
#	Dyy = np.log(yy[1::])-np.log(yy[0:len(yy)-1]) 
#	Dxx = np.log(xx[1::])-np.log(xx[0:len(yy)-1]) 
#	DyDx = Dyy/Dxx
#	print(DyDx) 
#	Dydx = (np.log(kyy)-np.log(yy))/(np.log(kxx)-np.log(xx))
	lenx=xx.shape[0]
	slenx=int(0.1*lenx)
	llenx=int(0.3*lenx)
	pxx=xx[slenx:llenx] 	
	pyy=yy[slenx:llenx] 	
	print(np.mean(pyy))
	yint = np.mean(pyy)
#	yy/=yint
	if l ==4 : 
		plt.plot(xx,yy,'b--',lw=2,label=r'$\mathrm{perm},\tilde{k}_{s}=10$')#r'${\lambda}=1.05$')
		#plt.plot(xx,yy,label=s)#r'$crosslink(w/o)$')
	elif l==2 :  
		plt.plot(xx,yy,'r--',lw=2,label=r'$\mathrm{perm},\tilde{k}_{s}=1000$')#r'${\lambda}=1.05$')
	elif l==3 :  
		plt.plot(xx,yy,'g--',lw=2,label=r'$\mathrm{perm},\tilde{k}_{s}=100$')#r'${\lambda}=1.05$')
		#plt.plot(xx,yy,markersize=10,label=s)#r'${\lambda}=1.2$')
	elif l==5 :  
		plt.plot(xx,yy,'r-.',lw=2,label=r'$\mathrm{perm},\tilde{k}_{s}=1$')#r'${\lambda}=1.05$')
	elif l==6 :  
		plt.plot(xx,yy,'g-.',lw=2,label=r'$\tilde{\epsilon}_{ss}=3.0,\tilde{k}_{s}=1000$')#r'${\lambda}=1.05$')
	elif l==7 :  
		plt.plot(xx,yy,'b-.',lw=2,label=r'$\tilde{\epsilon}_{ss}=3.0,\tilde{k}_{s}=100$')#r'${\lambda}=1.05$')
	elif l==8 :  
		plt.plot(xx,yy,'r-',lw=2,label=r'$\tilde{\epsilon}_{ss}=3.0,\tilde{k}_{s}=10$')#r'${\lambda}=1.05$')
	elif l==9 :  
		plt.plot(xx,yy,'g-',lw=2,label=r'$\tilde{\epsilon}_{ss}=3.0,\tilde{k}_{s}=1$')#r'${\lambda}=1.05$')
	elif l==10 :  
		plt.plot(xx,yy,'b-',lw=2,label=r'$\tilde{\epsilon}_{ss}=3.0,\tilde{k}_{s}=100$')#r'${\lambda}=1.05$')
		#plt.plot(xx,yy,'--',color='purple',lw=2,label=r'$\mathrm{perm},\tilde{k}_{s}=0$')#r'${\lambda}=1.05$')
	else :  
		plt.plot(xx,yy,'-',color='purple',lw=2,label=r'$\tilde{\epsilon}_{ss}=3.0,\tilde{k}_{s}=0$')#r'${\lambda}=1.05$')
		#plt.plot(xx,yy,markersize=10,label=s)#r'${\lambda}=1.2$')
	#lenx=xx.shape[0]
	#slenx=int(0.1*lenx)
	#llenx=int(0.3*lenx)
	#pxx=xx[slenx:llenx] 	
	#pyy=yy[slenx:llenx] 	
	#print(np.mean(pyy))
	#yint = np.mean(pyy)
	slenxa=int(0.01*lenx)
	llenxa=int(0.05*lenx)
	pxxa=xx#[slenxa:llenxa] 	
	pyya=yy#[slenxa:llenxa] 	
#	if l == 1 :
#		plt.plot(xx,yy,label=s)
#	else : 
#		plt.plot(xx,yy,label=s)

### fitting with C*exp(-At) ###
#	if l==2: 
	p0 = 2
	def monoExp(xx,t):
    			#return np.exp(-t * xx/(np.max(xx)))
    		return 6*t*xx
	params,cv = so.curve_fit(monoExp,pxx,pyy)
	t = params
	print (s,t[0])
	xxt = xx #np.linspace(np.min(xx),np.max(xx),500)
#	plt.plot(pxx,monoExp(pxx,t),'--')
#,label='Fitting curve ('+s+')') 
#	plt.plot(xxt,monoExp(xxt,t),'--') 
	dely = np.log(yy)-np.log(monoExp(xxt,t))
#	plt.plot(xxt,np.abs(dely),'r--')
	def monoExp(xx,t):
    		return t*xx**0.5
		#plt.plot(pxx,monoExp(pxx,t),'--') 
	params,cv = so.curve_fit(monoExp,pxxa,pyya)
	t = params
#	print (t[0])
#	plt.plot(pxxa,monoExp(pxxa,t),'--',label='Fitting curve ('+s+')') 
#	else: 
	zzx = xx[(np.abs(yy-0.1)<=0.1)]
#	print(zzx) 
#out_name = f"./test.txt"
#f_out = open(out_name, "w")
#f_out.write(f"t(tau)\t")
#f_out.write(f"bond_acf\n")
#for i in range(0, len(DyDx)):
#    f_out.write(f"{Dxx[i]}\t")
#    f_out.write(f"{DyDx[i]}\n")
#f_out.close()
plt.tick_params(axis='x',width=1.5,which='major', length=8,direction='in', labelsize=20)
plt.tick_params(axis='x',width=1.5,which='minor', length=5,direction='in', labelsize=20)
plt.tick_params(axis='y',width=1.5,which='major', length=8,direction='in', labelsize=20)
plt.tick_params(axis='y',width=1.5,which='minor', length=5,direction='in', labelsize=20)
#plt.tick_params(axis='x', direction='in',which='both', labelsize=20)
#plt.tick_params(axis='y', direction='in',which='both', labelsize=20)
ax = plt.gca()
ax.figure.set_size_inches(8, 6)
ax.spines['bottom'].set_linewidth(2)
ax.spines['left'].set_linewidth(2)
ax.spines['top'].set_linewidth(2)
ax.spines['right'].set_linewidth(2)
#for tick in ax.get_xticklabels():
#    tick.set_fontweight('bold')
#for tick in ax.get_yticklabels():
#    tick.set_fontweight('bold')
fs_per_line = Line2D([0], [0], linestyle='--',color='firebrick', lw=3, label='Unpin,nonsticker')
fs_01_line = Line2D([0], [0], linestyle='-.',color='firebrick', lw=3, label='Unpin,sticker')
fs_025_line = Line2D([0], [0], linestyle='-', lw=3,color='firebrick',label='Pin,nonsticker')
blank = Line2D([], [], linestyle='', label='')#color='red', lw=1.5, label='$f_s = 0.2$')

# --- 3. Create Proxy Artists for the "Marker" categories ---
# We use a neutral color (like dark red or black) just to show the shape
eps_0 = Line2D([0], [0], color='r',lw=3,  label='perm')
eps_1 = Line2D([0], [0], color='g',lw=3,  label=r'$\tilde{\epsilon}_{ss}=3.0$')
eps_2 = Line2D([0], [0], color='b',lw=3,  label=r'$\tilde{\epsilon}_{ss}=3.44$')
eps_3 = Line2D([0], [0], color='k',lw=3,  label=r'$\tilde{k}_{s}=1$')
eps_4 = Line2D([0], [0], color='purple',lw=3,  label=r'$\tilde{k}_{s}=0$')
#eps_3 = Line2D([0], [0], marker='s', color='w', markerfacecolor='firebrick', markersize=10, label=r'$\tilde{k}_{ss} = 100$')
#eps_5 = Line2D([0], [0], marker='^', color='w', markerfacecolor='firebrick', markersize=10, label=r'$\tilde{\tau}_\mathrm{\alpha,center}$')
#eps_6 = Line2D([0], [0], marker='s', color='w', markerfacecolor='firebrick', markersize=10, label=r'$\tilde{\tau}_\mathrm{\alpha,edge}$')# --- 4. Combine them into the legend ---
# You can pass all these handles as a list to plt.legend()
plt.legend(
    #handles=[fs_01_line, fs_025_line,blank,eps_0, eps_3, eps_5],
    #handles=[fs_per_line,fs_025_line,blank,blank,blank,eps_0, eps_1,eps_2,eps_3,eps_4],
    handles=[fs_per_line,fs_01_line,fs_025_line,eps_0, eps_1,eps_2],
    loc='upper left', # Adjust location as needed
    ncol=2,           # Setting 2 columns makes it look like the right image
    frameon=False     # Removes the box around the legend if you want it exactly like the right image
    ,fontsize=12	
)



#plt.legend(fontsize=20, frameon=False,edgecolor='black')
plt.xscale('log') 
plt.yscale('log') 
plt.xlim(1e-2,1e4)
plt.ylim(1e-3,1e1)
#plt.xlabel(r'${\tilde{t}/\tilde{\tau}_\mathrm{\alpha,K}}$',fontsize=25)
plt.xlabel(r'${\tilde{t}}$',fontsize=25)
plt.ylabel(r'${\langle{|\tilde{r}({\tilde{t}})-\tilde{r}(0)|}^{2}\rangle}$',fontsize=25)
#plt.ylabel(r'${Gel\ fraction}$',fontsize=25)
plt.tight_layout()
plt.savefig("test.png")
