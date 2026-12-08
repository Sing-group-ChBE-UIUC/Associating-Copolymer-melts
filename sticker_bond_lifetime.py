import gsd, gsd.hoomd
import gsd, gsd.hoomd
import freud
import numpy as np
import sys
import argparse
import matplotlib.pyplot as plt
import math 
R"""
Bond correlation function - ref: equation (16) in https://doi.org/10.1021/acs.macromol.3c01366
H(t0) is the number of dynamic bonds at t0 and H(t + t0) is the number of surviving dynamic bonds still consisting of the same sticky beads over an interval of t.
Once a bond breaks, it is not counted in H(t + t0) anymore (even if it reforms later).

What differs in alg2 and alg4?
--> Alg4: Normalized ACF by the value at t=0 at the end
Alg4 should be more correct.
"""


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

def construct_neighlist(r_A, r_B, lenbox):
    # pairwise displacement
    dr = r_A[:, None, :] - r_B[None, :, :]

    # periodic boundary condition (minimum image)
    dr = dr - lenbox * np.round(dr / lenbox)

    # pairwise distances
    dist = np.linalg.norm(dr, axis=2)

    return dist

def construct_neighlist_o(r_A, r_B, lenbox):
    """
    create neighbor list between type1 and type2 particles

    Parameters
    ----------
    r_A : TYPE
        DESCRIPTION.
    r_B : TYPE
        DESCRIPTION.
    lenbox : float
        length of box

    Returns
    -------
    neigh_arr : array of shape len(r_A)*len(r_B)
         distance between each AB pair

    """

    neigh_arr = np.ones((len(r_A), len(r_B)), dtype=float)

    for i in range(0, len(r_A)):
        for j in range(0, len(r_B)):
            """
            Which 3 columns x, y, and z
            """
            dr_pbc = pos_pbc(r_A[i], r_B[j], lenbox)
            # dr_pbc = vec_pbc(r_A[i,2:5], r_B[j,2:5], lenbox)
            dist = np.linalg.norm(dr_pbc)
            neigh_arr[i,j] = dist
    
    return neigh_arr

def construct_bond_list(neigh, rcut):
    """

    Parameters
    ----------
    neigh : array
        distance between each AB pair
    rcut : float
        cutoff radius for 3-body potential. Two atoms are considered bonded if their distance is within rcut

    Returns
    -------
    bond_list : bool array of bond information
        If value = 0: No bond between this pair
        If value = 1: A bond between this pair

    """
    rcut_arr = np.full_like(neigh, rcut)
    bond_arr = np.less(neigh, rcut_arr)
    # convert a bool array to integer: https://stackoverflow.com/questions/17506163/how-to-convert-a-boolean-array-to-an-int-array
    bond_list = bond_arr.astype(int)
    # or can do 
    # bond_list = bond_arr*1
    return bond_list

parser = argparse.ArgumentParser(description='Calculate bond correlation function from a gsd trajectory')

non_opt = parser.add_argument_group('mandatory arguments')

non_opt.add_argument('-i','--input', metavar="<gsd>", type=str,dest='input_file', required=True,
    help="gsd trajectory file to extract from")

non_opt.add_argument('-t','--time',\
                dest='time_freq', type=int,\
                required=True, help='Frequency to output trajectory')

args = parser.parse_args()
input_file = args.input_file
time_freq = args.time_freq
# output_file = args.output_file
# input_file = '/Users/weiimac/cluster_mount/dynamic-nw/data-dt-30mer-angle/nw.gsd'



print("Calculating bond correlation function for dynamic networks")
print("Inputs:",input_file)
# print("Output:",output_file)

# this is why I like gsd format - easy to open and iterate over and has all information needed
trajectory = gsd.hoomd.open(name=input_file)
N_frames = len(trajectory)

time_arr = []
dt = 0.0005*time_freq
len_box_alltime = []

#rcut = 1.02
rcut = 1.5
acf = np.empty((1,0))
Nb_ls = np.empty((1,0))
len_bond_avg = np.empty((1,0))
len_bond_all = []
#%%
num=int(N_frames/1.3)
bond_list_alltime = []
anti_bond_list_alltime = []
for i,frame in enumerate(trajectory):
  if i>=(num):
#         break
    
    sys.stdout.write("\rCurrent frame %3d/%3d"%(i,N_frames))
    sys.stdout.flush()

    # need box size
    Box = frame.configuration.box[0:3]
    print(Box)
    len_box_alltime.append(Box)

    # filter network beads (beads with type not equal to 3)
    atomtype = frame.particles.typeid
    bonds = frame.bonds.group
    unique_particles,counts = np.unique(bonds,return_counts=True)
    
    pos_xln = frame.particles.position[atomtype==1]
    pos_diol = frame.particles.position[atomtype==1]
#    pos_diol1 = frame.particles.position[atomtype==5]
#    pos_diol = np.concatenate((pos_diol0, pos_diol1), axis=0)

    box = freud.box.Box(Lx=Box[0], Ly=Box[1], Lz=Box[2])
    time_arr.append(dt*(i-num))
    
    neigh_arr = construct_neighlist(pos_xln, pos_diol, Box[0])
    bond_list = construct_bond_list(neigh_arr, rcut)
    np.fill_diagonal(bond_list, 0)
 #   anti_bond_list = np.ones(bond_list.shape) - bond_list
 #   np.fill_diagonal(anti_bond_list,0)
    anti_bond_list_in = np.sum(bond_list,axis=1) 
    anti_bond_list = np.zeros(anti_bond_list_in.shape) 
    anti_bond_list[anti_bond_list_in==0] = 1
    print(anti_bond_list) 
   # anti_shape = anti_bond_list.shape
   # anti_bond_list = np.ones(anti_shape) - anti_bond_list
   # print(bond_list)
    bond_list_alltime.append(bond_list)
    anti_bond_list_alltime.append(anti_bond_list)

print("")
bond_list_alltime = np.array(bond_list_alltime)
anti_bond_list_alltime = np.array(anti_bond_list_alltime)
m = bond_list_alltime.shape
dt_arr = np.arange(0, m[0])
count_arr = np.zeros_like(dt_arr, dtype=float)
acf_arr = np.zeros_like(dt_arr, dtype=float)

acount_arr = np.zeros_like(dt_arr, dtype=float)
aacf_arr = np.zeros_like(dt_arr, dtype=float)
avg_anti = np.mean(anti_bond_list_alltime,axis=0) 
#avg_anti[avg_anti<1] = 0 
#print(avg_anti)
R"""
Use different frames as t0 and calculate the bond correlation function (similar to how to calculate MSD)
"""
for i in range(0, m[0]): # i-th frame be t0 
# for i in range(0, 1): # i-th frame be t0
    blist_init = bond_list_alltime[i].copy()
    blist_start = bond_list_alltime[i].copy()
    for j in range(i, m[0]): # j-th fream be t
        dt = j-i
        # print(dt)
        R""" 
        Bond correlation function - ref: equation (16) in https://doi.org/10.1021/acs.macromol.3c01366
        H(t0) is the number of dynamic bonds at t0 and H(t + t0) is the number of surviving dynamic bonds still consisting of the same sticky beads over an interval of t.
        Once a bond breaks, it is not counted in H(t + t0) anymore (even if it reforms later).
        """

        bond_list = bond_list_alltime[j].copy()
        btb0 = np.multiply(blist_start, bond_list)
        acf_arr[dt] += np.sum(btb0)*np.sum(blist_init)
        blist_start = blist_start*bond_list.copy()
        count_arr[dt] += 1

for i in range(0, m[0]): # i-th frame be t0 
# for i in range(0, 1): # i-th frame be t0
    ablist_init = anti_bond_list_alltime[i].copy()-avg_anti
    ablist_start = anti_bond_list_alltime[i].copy()-avg_anti
    for j in range(i, m[0]): # j-th fream be t
        dt = j-i
        # print(dt)
        R""" 
        Bond correlation function - ref: equation (16) in https://doi.org/10.1021/acs.macromol.3c01366
        H(t0) is the number of dynamic bonds at t0 and H(t + t0) is the number of surviving dynamic bonds still consisting of the same sticky beads over an interval of t.
        Once a bond breaks, it is not counted in H(t + t0) anymore (even if it reforms later).
        """

        abond_list = anti_bond_list_alltime[j].copy()-avg_anti
        btb0 = np.multiply(ablist_start, abond_list)
        aacf_arr[dt] += np.sum(btb0)*np.sum(ablist_init)
        ablist_start = ablist_start*abond_list.copy()
        acount_arr[dt] += 1
# print(acf_arr)
# print(count_arr)

acf = np.divide(acf_arr, count_arr)
acf = np.divide(acf, acf[0]) # normalize by the value at t=0 at the end
out_name = f"./bcf_diss.txt"
f_out = open(out_name, "w")
f_out.write(f"t(tau)\t")
f_out.write(f"bond_acf\n")
for i in range(0, len(acf)):
    f_out.write(f"{time_arr[i]}\t")
    f_out.write(f"{acf[i]}\n")
f_out.close()

aacf = np.divide(aacf_arr, acount_arr)
aacf = np.divide(aacf, aacf[0]) # normalize by the value at t=0 at the end
out_name = f"./bcf_diss_anti.txt"
f_out = open(out_name, "w")
f_out.write(f"t(tau)\t")
f_out.write(f"bond_acf\n")
for i in range(0, len(aacf)):
    f_out.write(f"{time_arr[i]}\t")
    f_out.write(f"{aacf[i]}\n")
f_out.close()
# # 2. Number of bonds
# out_name = f"./num_bond-1+2.txt"
# f_out = open(out_name, "w")
# f_out.write(f"t(tau)\t")
# f_out.write(f"N_bond\n")
# for i in range(0, len(Nb_ls)):
#     f_out.write(f"{time_arr[i]}\t")
#     f_out.write(f"{Nb_ls[i]}\n")
# f_out.close()

# # 3. Average bond length
# out_name = f"./len_bond-1+2.txt"
# f_out = open(out_name, "w")
# f_out.write(f"t(tau)\t")
# f_out.write(f"len_bond\n")
# for i in range(0, len(len_bond_avg)):
#     f_out.write(f"{time_arr[i]}\t")
#     f_out.write(f"{len_bond_avg[i]}\n")
# f_out.close()

# # 4. Bond length distribution
# out_name = f"./dist_bond-1+2.txt"
# f_out = open(out_name, "w")
# f_out.write(f"len_bond\t")
# f_out.write(f"counts\n")
# for i in range(0, len(r)):
#     f_out.write(f"{r[i]}\t")
#     f_out.write(f"{b_dist_avg[i]}\n")
# f_out.close()

print("\nDONE")
# exit(0)
