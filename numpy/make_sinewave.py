import numpy as np

def make_sine_wave_numpy(A, f, start, stop):

    step = 1/(f * 30)
    t= np.arrange(
        start, stop, step
    ) 
    v_out = A  * np.sin(2 * np.pi * f * t)
    return t,v_out