"""Finite closed systems. Evaluate a one-site marginal conditional on total gap count."""
import csv
from math import comb
from fractions import Fraction as F
import numpy as np
from scipy.signal import fftconvolve
from cooperation import ROOT

def layer(size,odds,k):
    # Binomial coefficients scaled to one at the mode. Avoid huge factorials.
    mode=min(k,int((size+1)*odds/(1+odds)))
    out=np.zeros(k+1)
    out[mode]=1.
    factor=float(odds)
    for j in range(mode,min(k,size)):
        out[j+1]=out[j]*((size-j)*factor/(j+1))
    for j in range(mode,0,-1):
        out[j-1]=out[j]*(j/((size-j+1)*factor))
    return out

def root_prob(g,N):
    a=F(688,g)
    z=F(g-1,711)
    k=g**N
    parts=layer(710,z,k)
    for h in range(1,N):
        w=layer(711*688**h,z/a**h,k)
        parts=fftconvolve(parts,w)[:k+1]
    assert parts[k]>0 and parts[k-1]>0
    return float(z)*parts[k-1]/(parts[k]+float(z)*parts[k-1])

def direct(g):
    k=g**2
    weights=[comb(711,j)*comb(711*688,k-j)*F(688,g)**j for j in range(k+1)]
    return sum(i*w for i,w in enumerate(weights))/(711*sum(weights))

def run():
    with (ROOT/'closed.csv').open('w',newline='') as f:
        tab=csv.writer(f)
        tab.writerow(['factor','depth','fixed_gaps','first_site_gap_probability','predicted_limit'])
        for g in [5,6]:
            goal=(g-1)/(711+g-1)
            print('Growth',g,'target',goal)
            for N in range(1,7):
                p=root_prob(g,N)
                if N==1:assert abs(p-g/711)<1e-14
                if N==2:assert abs(p-float(direct(g)))<1e-14
                tab.writerow([g,N,g**N,p,goal])
                print('  ',N,g**N,round(p,10))
            assert abs(p-goal)<1e-6
if __name__=='__main__':run()
