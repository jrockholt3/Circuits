import numpy as np
from circuits import LCR
from matplotlib import pyplot as plt

L = np.double(1e-3)
R = np.double(100)
C = np.double(.1e-6)

lcr1 = LCR(L,C,R)
f_in = np.double(1000)
w_in = np.double(f_in/2/np.pi)
w_in = lcr1.w0
t = np.linspace(0.0,.001,1000, dtype=np.double)
s = np.linspace(lcr1.w0/100, lcr1.w0*100,1000)
f = 24*np.sin(w_in*t, dtype=np.double)
print(lcr1.gain(lcr1.w0))
print(lcr1.gain(lcr1.w0*1.2))
G = lcr1.gain(s,makePlot=True)
I = lcr1.calc_I_conv(t,f,makePlot=True)

