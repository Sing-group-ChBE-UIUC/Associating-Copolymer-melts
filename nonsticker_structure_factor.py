import gsd, gsd.hoomd
import freud
import numpy as np
import sys
import argparse
import matplotlib.pyplot as plt
import math 

def my_legal_kvecs(maxn, lbox):
    """ Calculate k vectors commensurate with a cubic box.
    
    Consider only k vectors in the all-positive octant of reciprocal space.
    
    Args:
      maxn : maximum value for nx, ny, nz; maxn+1 is number of k-points along each axis
      lbox : side length of cubic cell
    
    Return:
      array of shape (nk, ndim): collection of k vectors
    """
    kvecs = []
    for i in range(0, maxn+1):
          for j in range(0, maxn+1):
              for k in range(0, maxn+1):
                  c = 2*math.pi/lbox
                  ki = np.array([c*i, c*j, c*k])
                  kvecs.append(ki)
    return np.array(kvecs)
def pos_pbc(x0, x1, lb):
    """

    Parameters
    ----------
    x0 : array of any shape
        position of A atom
    x1 : array of any shape
        position of B atom
    lb : float
        box length

    Returns
    -------
    d : array of the same shape as x0 and x1
        vection from atom A to atom B (corrected with pbc)

    """
    
    d = x1 - x0
    d -= lb*np.round(d/lb)
    return d

def vec_pbc(dr, lb):
    """

    Parameters
    ----------
    dr : array of any shape
        
    
    lb : float
        box length

    Returns
    -------
    d : array of the same shape as dr
        vector corrected wtih pbc
    """
    
    d = dr
    
    # d -= lb*np.round(np.divide(d, lb))
    d -= np.multiply(lb, np.round(np.divide(d, lb)))
    return d

def relaxation_time_exp(a):
    """
    Parameters
    ----------
    a : array of auto correlation function
        DESCRIPTION.

    Returns
    -------
    i : TYPE
        DESCRIPTION.
    acf_time : float
        relaxation time defined as 1/e criteria

    """
    for i in range(0, len(a)):
        if (a[i] < (1/np.exp(1)) ):
            acf_time = i
            break
    return acf_time
parser = argparse.ArgumentParser(description='Calculate ISF from isf.gsd (short)')

non_opt = parser.add_argument_group('mandatory arguments')

non_opt.add_argument('-i','--input', metavar="<gsd>", type=str,dest='input_file', required=True,
    help="gsd trajectory file to extract from")
non_opt.add_argument('-ar', dest='AR', type=int, required=True, help='Aspect ratio of penetrant')

# non_opt.add_argument('-o','--out', metavar='<txt>', dest='output_file', required=True,
#                    help='Name for the output txt file')

args = parser.parse_args()
input_file = args.input_file
AR = args.AR
# output_file = args.output_file
# input_file = '../data/f0.125-T0.7-isf.gsd'
# output_file = '../data/voro_BTBP-nvt'

num_grid = 20 

print("Calculating center of mass MSD for non-spherical penetrants")
print("Inputs:",input_file)
# print("Output:",output_file)

# this is why I like gsd format - easy to open and iterate over and has all information needed
trajectory = gsd.hoomd.open(name=input_file)
N_frames = len(trajectory)
time_arr = []
dt = 0.0005*100000
pos_pene_com_alltime = []
len_box_alltime = []
rdf_alltime = []
Smm_alltime = []
#%%
for i,frame in enumerate(trajectory):
#  if i >= 10000 :  
    sys.stdout.write("\rCurrent frame %3d/%3d"%(i,N_frames))
    sys.stdout.flush()
    # need box size
    Box = frame.configuration.box[0:3]
    len_box_alltime.append(Box)

    # filter network beads (beads with type not equal to 3)
    atomtype = frame.particles.typeid
    bonds = frame.bonds.group
    unique_particles,counts = np.unique(bonds,return_counts=True)
    networkbeads = unique_particles[(atomtype[:len(unique_particles)]!=5)]
    #pos_networkbeads = frame.particles.position[networkbeads]
    pos_networkbeads = frame.particles.position[(atomtype==0) | (atomtype==4)]

    box = freud.box.Box(Lx=Box[0], Ly=Box[1], Lz=Box[2])
    
    
    
    time_arr.append(dt*i)
    

    # filter penetrants based on atom type (penetrnat = type 3)
    # atomtype = frame.particles.typeid
#    penetrants = (atomtype==5)
#    pos_penetrants = frame.particles.position[penetrants]
    
    ### (Non-spherical) Calculate center of mass for each penetrant and append them in a list 
#    pos_pene_com_current = []
#    for j in range(0, 3):
#        system = freud.AABBQuery(box, pos_penetrants[AR*j:AR*j+AR,:])
#        cl = freud.cluster.Cluster()
#        cl.compute(system, neighbors={"r_max": 0.4999*Box[0]})
    
#        clp = freud.cluster.ClusterProperties()
#        clp.compute(system, cl.cluster_idx);
        
#        for j, c in enumerate(clp.centers):
#            pos_pene_com_current.append(c)
#    pos_pene_com_alltime.append(pos_pene_com_current)
    
    # ### (Spherical) Append penetrant position directly in a list
#    pos_pene_com_alltime.append(pos_penetrants)
    
    # calculate S(k) of matrix at each frame
    coord_m = pos_networkbeads
    kvecs = my_legal_kvecs(num_grid, Box[0])
    kmags = [np.linalg.norm(kvec) for kvec in kvecs ]
    unique_kmags = np.unique (kmags)
    
    mrhok = np.zeros(len(kvecs), complex)
    rhok = np.zeros(len(kvecs), complex)
    for i in range(0, len(kvecs)):
        k_tmp = kvecs[i]
        kdotr = np.dot(coord_m, k_tmp)
        kdotr_p = 1j*kdotr[:, np.newaxis]
        mrhok[i] = np.sum(np.exp(kdotr_p))
        
        kdotr_m = -1j*kdotr[:, np.newaxis]
        rhok[i] = np.sum(np.exp(kdotr_m))
    
    strfac = np.multiply(rhok, mrhok)/float(len(coord_m))
    
    unique_sk = np.zeros ( len ( unique_kmags ) )
    for iukmag in range ( len ( unique_kmags ) ) :
        kmag = unique_kmags [ iukmag ]
        idx2avg = np.where (kmags==kmag)
        unique_sk[iukmag] = np.mean(strfac[idx2avg])
    Smm_alltime.append(unique_sk)


#%%
Smm_alltime = np.asarray(Smm_alltime)
Smm_avg = np.average(Smm_alltime, axis=0)
#fig, (ax1) = plt.subplots(nrows=1, ncols=1, figsize=(8,6), sharex = False)
#ax1.plot(unique_kmags[1:], Smm_avg[1:], linewidth=2)
#plt.show()
#%%
#first_peaks = Smm_avg[unique_kmags<8]
# index_k_max = np.argwhere(first_peaks[1:]==np.max(first_peaks[1:]))
# k_max = unique_kmags[index_k_max+1]
# kvecs_max = []
# 
# k_diff = kmags - k_max
# index_peak = abs(k_diff) < 1E-6
# kvec_peak = kvecs[index_peak.reshape(-1), :]
# for i in range(0, len(kvecs)):
#     if abs(np.linalg.norm(kvecs[i]) - k_max) < 1E-6:
#         kvecs_max.append(kvecs[i])
#     
# #%%
# pos_pene_com_alltime = np.asarray(pos_pene_com_alltime)
# len_box_alltime = np.asarray(len_box_alltime)
# #%%
# F_s = []
# m = np.shape(pos_pene_com_alltime)
# 
# for i in range(0, m[0]):
#     cos_avg = 0.0
#     for j in range(0, len(kvec_peak)):
#         ### Calculate displacement based on unwrapped coordinates
#         if i==0:
#             dr_unwrap = pos_pene_com_alltime.copy()[i:,:] - pos_pene_com_alltime.copy()[:,:]
#         else:
#             dr_unwrap = pos_pene_com_alltime.copy()[i:,:] - pos_pene_com_alltime.copy()[:-i,:]
#             
#         lbox_drshape = len_box_alltime[i:]
#         lbox_drshape = np.reshape(lbox_drshape, (len(lbox_drshape),1,3))
#         dr_pbc = vec_pbc(dr_unwrap.copy(), lbox_drshape)
#         
#         ### dot product of q-vector and dr_unwrap
#         qmulipdr = np.multiply(kvecs_max[j], dr_pbc)
#         qdotdr = np.sum(qmulipdr, axis=2)
#         
#         ### cos of dot product
#         cos_dot = np.cos(qdotdr)
#         
#         ### Average
#         cos_sum = np.sum(cos_dot, axis=0)
#         cos_avg += np.sum(cos_sum)/(float(len(cos_dot)*len(cos_sum)))
#         
#     cos_avg = cos_avg/float(len(kvecs_max))
#     F_s.append(cos_avg)
# # fig, (ax1) = plt.subplots(nrows=1, ncols=1, figsize=(8,6), sharex = False)
# # ax1.plot(np.asarray(time_arr), F_s, linewidth=2)
# # # ax1.set_xscale('log')
# # # ax1.set_yscale('log')
# # tp = relaxation_time_exp(F_s)
# # tau_pene = time_arr[tp]
# # ax1.plot(tau_pene, F_s[tp], marker = 'o', color='red', alpha=1, linewidth=0, markersize=10)
# 

#%% Output structure factor, k-vectors for the first peak, isf, and penetrant alpha time
out_name = f"./Smm.txt"
f_out = open(out_name, "w")
f_out.write(f"k\t")
f_out.write(f"S_mm(k)\n")
for i in range(1, len(unique_kmags)):
    f_out.write(f"{unique_kmags[i]}\t")
    f_out.write(f"{Smm_avg[i]}\n")
f_out.close()

#out_name = f"./k-vectors.txt"
#f_out = open(out_name, "w")
#f_out.write(f"k_x\t")
#f_out.write(f"k_y\t")
#f_out.write(f"k_z\n")
#for i in range(0, len(kvec_peak)):
#    f_out.write(f"{kvec_peak[i][0]}\t")
#    f_out.write(f"{kvec_peak[i][1]}\t")
#    f_out.write(f"{kvec_peak[i][2]}\n")
#f_out.close()

#out_name = f"./isf.txt"
#f_out = open(out_name, "w")
#f_out.write(f"t(tau)\t")
#f_out.write(f"ISF\n")
#for i in range(0, len(F_s)):
#    f_out.write(f"{time_arr[i]}\t")
#    f_out.write(f"{F_s[i]}\n")
#f_out.close()

print("\nDONE")
# exit(0)
