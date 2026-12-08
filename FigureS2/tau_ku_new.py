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

for l in range(2,2+int(argv[1])):
	x=[]
	y=[]
### read txt file ####
	f = open(argv[l], "r")
	s = argv[l].replace(".txt", "")
	reader = csv.reader(f, delimiter='\t') 
	i=0
	for row in reader : 
		if i > 0:
			if l==1: 
				x.append(float(row[0]))		
				y.append(float(row[1]))
			else: 	
				x.append(float(row[0]))		
				y.append(float(row[1]))
			if (float(row[1]) < 0): break 
		#	x.append(float(row[0]))		
	#		y.append(float(row[1]))
		i=i+1

### plot ###
	xx=np.array(x)
	yy=np.array(y)
	leng = len(xx)
#	xx = xx[:int(leng*0.9)]
#	yy = yy[:int(leng*0.9)]
	yinf = np.mean(yy[-int(len(xx)/10):]) 
	print(yinf)
	ydev = np.sum((yy[-int(len(xx)/10):]-yinf)**2)
#	print(ydev )
	if (ydev) >= 1e-2: 
		print ("high risk") 
	
	if yinf < 0: 
		yinf = 0 
#	if l == 1 :
	inty = 1.0 -yinf
#	plt.plot(xx,(yy-yinf)/inty,label=s)
	if l==2: 
		plt.plot(xx,(yy),lw=3,label='Pin')
	if l==3: 
		plt.plot(xx,(yy),lw=3,label=r'$\tilde{k}_{s}=10$')
	if l==4: 
		plt.plot(xx,(yy),lw=3,label=r'$\tilde{k}_{s}=1$')
	if l==5: 
		plt.plot(xx,(yy),lw=3,label='Unpin')
#	else : 
#		plt.plot(xx,yy,'o',label=s)

### fitting with (C-Cinf)*exp(-At)+Cinf ### Tsai-wei paper
	p0 = 50
#	print(yinf)
	def monoExp(xx,t):
    		return (1.0-yinf)*np.exp(-xx*t) + yinf 

	params,cv = so.curve_fit(monoExp,xx/np.max(xx),yy)
	t = params
#	print(np.max(xx)/t[0]) 
#	print (f"relaxation time {np.max(xx)/t}")
	#plt.axhline(np.exp(-1)) 
	if l!= 5: 
		plt.axhline(yinf,color='black',linestyle='--',lw=2) 
#	plt.plot(xx,monoExp(xx/np.max(xx),t),'--',label='Fitting curve ('+s+')') 
	yt = (1.0-yinf)*np.exp(-1) + yinf
#	print(yt)
	tau = xx[(np.abs(yy-yt)<=1e-1)]
	dtau = xx[1]-xx[0]
#	tau0 = xx[(yy>0.1)][-1]
#	y0 = yy[(yy>0.1)][-1]
	tau1 = xx[(yy<yt)][0]
	y1 = yy[(yy<yt)][0]
	index = np.where(xx==tau1)[0] 
#	tau0 = tau1-dtau
	tau0 = xx[index-1]
#	y0 = yy[(xx==tau0)]
	y0 = yy[index-1]
	f_tau = (tau0*(y1-yt)+tau1*(yt-y0))/(y1-y0)
#print(yinf,yt)
print(f_tau[0])

#	print(np.mean(tau*0.0005)) 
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
plt.xlabel(r'$\tilde{t}$',fontsize=25)
#plt.ylabel(r'${{\tilde{\tau}}_{\alpha}}$',fontsize=25)
plt.ylabel(r'${C_\mathrm{Kuhn,o}(\tilde{t})}$',fontsize=25)
#plt.xlim(1.0,1.7)
plt.ylim(0,1.0)
plt.xscale('log')
plt.savefig("test.png",bbox_inches='tight')
#plt.legend()
#plt.xscale('log') 
#plt.xlim(0,5000)
#plt.xlabel('time steps(#)')
#plt.ylabel('bond acf (-)')
#plt.savefig("test.png")
