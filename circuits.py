import numpy as np
from matplotlib import pyplot as plt

class LCR():
    def __init__(self, L, C, R, name_str=''):
        self.L = np.double(L)
        self.R = np.double(R)
        self.C = np.double(C)
        self.w0 = 1 / np.sqrt(self.L*self.C, dtype=np.double)
        self.Z = self.R/2 * np.sqrt(self.C/self.L)
        self.a = self.R/(2 * self.L)
        if np.sqrt(1/(self.L*self.C)) > self.a**2:
            self.wd = np.sqrt(1/(self.L*self.C) - self.a**2)
        else:
            self.wd = self.w0
        self.name = name_str

    def ht(self, t:np.double):
        h = (1/self.L) * np.exp(-self.a * t) * (np.cos(self.wd*t) - self.a/self.wd*np.sin(self.wd*t))
        return h
    
    def gain(self, w:np.double, print_result=False, makePlot=False):
        G = w / np.sqrt((-w**2 + 1/(self.L * self.C))**2 + (self.R*w/self.L)**2)
        if print_result and not makePlot:
            print(self.name, ' gain @w=', str(w),', ',str(G))
        elif makePlot:
            fig = plt.figure()
            ax = fig.add_subplot(2,1,1)
            ax.plot(w,G)
            y = np.linspace(0,self.gain(self.w0),2)
            x = np.ones_like(y)*self.w0
            ax.plot(x,y,color='r')
            ax.set_yscale('log')
            ax.set_xscale('log')
            plt.show()
        return G

    def calc_I(self, t:np.double, V:np.double):
        return self.ht(t) * V
    
    def calc_I_conv(self, t: np.ndarray, V: np.ndarray, makePlot=False):
        dt = t[1] - t[0]
        ht = self.ht(t)
        I = np.convolve(V, ht, mode='same') * dt
        if makePlot:
            fig = plt.figure()
            plt.plot(t,V,color='r',label='V')
            plt.plot(t,I,color='b',label='I')
            plt.legend()
            plt.show()
        return I
    

class passiveBandpass():
    def __init__(self, C1, C2, R1):
        self.C1 = np.double(C1)
        self.C2 = np.double(C2)
        self.R1 = np.double(R1)

    

class basic_component():
    def __init__(self, type, input, outputs):
        self.type = type # component type, resistor, capictor, inudctor, diode
        self.input = input # component that supplies voltage/current
        self.outputs = outputs # component further down the circuit


    
        