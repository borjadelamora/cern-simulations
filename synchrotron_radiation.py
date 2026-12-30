import numpy as np
import matplotlib.pyplot as plt
from scipy.constants import c, pi, hbar, m_e, e, epsilon_0, electron_volt


# Constants
MAGNETIC_FIELD_STRENGTH = 0.7  # in Tesla
INTERVALS = 200     # Graph Plot Intervals

def synchrotron_radiation(v, lorentz_factor):
    # E = lorentz_factor * m_e * c ** 2
    radius = (lorentz_factor * m_e * v) / (MAGNETIC_FIELD_STRENGTH * e)
    energy = (3 * hbar * c * lorentz_factor ** 3) / (2 * radius)

    B = v / c
    power = ((e ** 2 * c) / (6 * pi * epsilon_0)) * (lorentz_factor ** 4) * ((B ** 4) / (radius ** 2))

    return energy, power


def intensity_energy(energy_gev, intensity):
    # Mark Points
    indices = np.linspace(0, INTERVALS - 1, 7, dtype=int)  # Get 10 evenly spaced indices
    plt.scatter(energy_gev[indices], intensity[indices], color='red', label='Key Points')

    for i in indices:
        plt.annotate(f'({energy_gev[i]:.2f}, {intensity[i]:.2f})', (energy_gev[i], intensity[i]),
                     xytext=(-6, 4), textcoords='offset points', fontsize=9, ha='right', va='bottom')

    plt.plot(energy_gev, intensity)
    plt.xlim(0.2, 4.15)
    plt.ylim(0, 520)
    plt.title('Power radiated by one electron against beam energy')
    plt.xlabel('Energy of Beam (GeV)')
    plt.ylabel('Power radiated (nW)')
    plt.show()


energy_gev = np.linspace(1, 4, INTERVALS)
energy_j = energy_gev * electron_volt * 1e9

v = c * (1 - ((m_e * c ** 2) / (energy_j + m_e * c ** 2)) ** 2) ** .5
lorentz_factor = 1 / (1 - (v / c) ** 2) ** .5
energy, power = synchrotron_radiation(v, lorentz_factor)
intensity_energy(energy_gev, power * 1e9)
