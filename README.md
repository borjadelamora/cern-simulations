# CERN Simulations

Python simulations of the radiation a high-energy electron beam produces when it
strikes a target. These are updated versions of the simulations I wrote for our
group's proposal to CERN's Beamline for Schools competition, *Testing the Imaging
Properties of Synchrotron Radiation and Bremsstrahlung with a Self-Designed X-Ray
Camera*.

A full write-up of the physics, with the derivations behind each figure, is on my
website: https://borjadelamora.com/cern-simulations

## What each script does

| Script | Description |
| --- | --- |
| `synchrotron_radiation.py` | Plots the power radiated by an electron as a function of beam energy, for a fixed magnetic field. |
| `bremsstrahlung.py` | Estimates the power emitted per unit angular frequency when a single electron is deflected by a lead target, integrating over the impact parameter. |
| `xray_camera.py` | Models a Gaussian electron beam passing through the detector stages (target, photocathode, scintillator, phosphor screen) and shows the resulting intensity map. |

The `experiments/` folder holds earlier, rougher scripts kept for reference:
`bremsstrahlung_3d.py`, `deflection.py`, `frequency.py` and `photocathode.py`.
They have not been updated.

## Results

Power radiated by a single electron as the beam energy is swept from 1 to 4 GeV,
in a 700 mT field:

![Synchrotron power against beam energy](images/synchrotron_power.webp)

Power emitted in bremsstrahlung by a single electron striking the lead target,
against the initial beam energy:

![Bremsstrahlung power against beam energy](images/bremsstrahlung_power.webp)

The intensity pattern expected at the detector for a beam with a Gaussian
distribution:

![Gaussian beam intensity pattern](images/gaussian_beam_pattern.webp)

## Running

```bash
pip install -r requirements.txt
python synchrotron_radiation.py
```

Each script is run on its own and opens its plots in a window. `xray_camera.py`
and `bremsstrahlung.py` use Tkinter, which ships with most Python installations.

## Physics references

The integration limits for bremsstrahlung are based on Chapter 7 of the MIT
OpenCourseWare notes on
[Electromagnetic Interactions](https://ocw.mit.edu/courses/22-105-electromagnetic-interactions-fall-2005/).
The equations for the radiated power can be found in Zeković et al.,
[Relativistic Non-Thermal Bremsstrahlung Radiation](https://arxiv.org/abs/1310.5639) (2013).
This is a simplified estimate that leaves out electron recoil and atomic screening.

## Licence

Released under the MIT Licence. See [LICENSE](LICENSE).
