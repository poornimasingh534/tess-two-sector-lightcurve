# TESS Multi-Sector Light Curve Analysis

## Abstract

This study examines multi-sector photometric data collected by the Transiting Exoplanet Survey Satellite (TESS). The light curves from various observing sectors were independently normalized and combined to create a longer observational time baseline. We explored periodic variability using Lomb–Scargle periodogram analysis, which was then confirmed through phase folding. No notable astrophysical periodicity was found for the chosen target, thus completing a thorough and scientifically sound time-series analysis process.
---
 ## Project Overview  
This project aims to conduct a research-oriented analysis of TESS light curve data without utilizing high-level wrappers like lightkurve, to develop a more profound insight into the data's structure and processing.  
The workflow involves:  
Reading FITS files of TESS PDCSAP light curves  
Normalizing data sector by sector  
Combining multiple sectors into a unified light curve  
Conducting period analysis with the Lomb–Scargle method  
Validating results through phase folding  
---
## Data Overview  
Mission: Transiting Exoplanet Survey Satellite (TESS)  
Data format: PDCSAP light curves  
File type: FITS  
Columns utilized:  
TIME (Barycentric TESS Julian Date)  
PDCSAP_FLUX  
---
## Output and Results  
1️ Multi-Sector Light Curve  
Displays combined TESS observations from various sectors  
Each sector is normalized separately  
Gaps indicate sector boundaries or data interruptions  
2️ Lomb–Scargle Periodogram  
Employed to identify periodic signals in unevenly sampled data  
No significant astrophysical periodicities were found  
Peaks observed at very short periods are attributed to instrumental cadence or noise  
3️ Phase-Folded Light Curve  
Light curve folded according to the identified period  
The even distribution confirms the absence of substantial periodic variability  
---
## Scientific Interpretation
The analyzed target does not exhibit significant periodic variability within the available TESS observing sectors. The detected short-period signals are consistent with instrumental or sampling effects. This result is scientifically valid, as many stars are intrinsically non-variable.
---
## Skills Demonstrated  
Managing astronomical data with FITS files  
Conducting time-series analysis on photometric data from space  
Normalizing and stitching data from multiple sectors  
Performing Lomb–Scargle periodogram analysis  
Validating signals through phase folding  
Creating scientific plots and ensuring reproducible analysis  
Debugging and controlling backend processes in Matplotlib  
---
## Future Tasks  
Utilize the pipeline on known variable stars such as RR Lyrae and eclipsing binaries.  
Incorporate more TESS sectors to broaden the time span.  
Execute detrending prior to conducting period analysis.  
Contrast the SAP and PDCSAP flux products.  