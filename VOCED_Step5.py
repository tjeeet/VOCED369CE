import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy
from scipy.optimize import curve_fit

df = pd.read_csv('SEIP_data.csv')

x = [1.235,1.662,2.159,3.600,4.500,5.800,8.000,24.00]
cols = ['j','h','k','i1_f_ap2','i2_f_ap2','i3_f_ap2','i4_f_ap2','m1_f_psf']
y = np.array([df[val].iloc[0] for val in cols])*1e-6 # Get the flux density values for the first row of the dataframe

plt.scatter(x, y, label = 'Observed Data', color='blue', marker='o', s=50)
plt.xlabel('Wavelength (µm)')
plt.ylabel('Flux Density (Jy)')
plt.legend()


def linear_fit(x, m, b):
    return m * x + b

popt_line, pcov_line = scipy.optimize.curve_fit(linear_fit, x, y) 
m, b = popt_line

x_smooth = np.linspace(min(x), max(x), 300)
plt.figure()
plt.scatter(x, y, label='Observed Data', color='blue', marker='o', s=50)
plt.plot(x_smooth, linear_fit(x_smooth, m, b), label=f'Linear Fit: y = {m:.4f}x + {b:.4f}', color='red')
plt.xlabel('Wavelength (µm)')
plt.ylabel('Flux Density (Jy)')
plt.title('Linear Fit to Observed Data')
plt.legend()
plt.show()

def quadratic_model(x, a, b, c):
    return a * x**2 + b * x + c 

popt_quad, pcov_quad = curve_fit(quadratic_model, x, y)
a, b, c = popt_quad

plt.figure()
plt.scatter(x, y, label='Observed Data', color='blue', marker='o', s=50)
plt.plot(x_smooth, quadratic_model(x_smooth, a, b, c), label=f'Quadratic Fit: y = {a:.4f}x² + {b:.4f}x + {c:.4f}', color='green')
plt.xlabel('Wavelength (µm)')
plt.ylabel('Flux Density (Jy)')
plt.title('Quadratic Fit to Observed Data')
plt.legend()


def blackbody_model(x, T, N):
    h = 6.62607015e-34  # Planck's constant (J·s)
    c = 3.0e8          # Speed of light (m/s)
    k = 1.380649e-23   # Boltzmann's constant (J/K)
    
    x_meters = x * 1e-6  
    b_nu = ((2 * h * c) / (x_meters**3)) * (1 / (np.exp((h * c) / (x_meters * k * T)) - 1))
    return N * b_nu * 1e26  # Convert to Jy     

popt_bb, pcov_bb = curve_fit(blackbody_model, x, y, p0=[5000, 1e-20])
T_fit, N_fit = popt_bb

print(f"Fitted Temperature: {T_fit:.1f} K")
print(f"Normalization Constant: {N_fit:.3e}")

plt.figure()
plt.scatter(x, y, label='Observed Data', color='blue', marker='o',  s=50)
plt.plot(x_smooth, blackbody_model(x_smooth, T_fit, N_fit), label=f'Blackbody Fit: T = {T_fit:.1f} K', color='orange')
plt.xlabel('Log(Wavelength (µm))')
plt.ylabel('Log(Flux Density (Jy))')
plt.title('Blackbody Fit to Observed Data')
plt.legend() 
plt.loglog()
plt.show()