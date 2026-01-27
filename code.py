import numpy as np
import matplotlib.pyplot as plt
from astropy.io import fits
from astropy.timeseries import LombScargle
import matplotlib
matplotlib.use("Agg")


fits_files = ["tess2018206045859-s0001-0000000025063296-0120-s_lc.fits","sector2_lc.fits"]
all_time = []
all_flux = []
for file in fits_files:
   with fits.open(file) as hdu1:
      data = hdu1[1].data
      time = data["TIME"]
      flux = data["PDCSAP_FLUX"]
      mask = np.isfinite(time)& np.isfinite(flux)
      time = time[mask]
      flux = flux[mask]
      flux = flux/np.median(flux)
      all_time.append(time)
      all_flux.append(flux)
      time = np.concatenate(all_time)
      flux = np.concatenate(all_flux)
      plt.figure()
      plt.scatter(time,flux,s=2)
      plt.xlabel("time(BJD)")
      plt.ylabel("normalized flux")
      plt.title("tess multi-sector light curve")
      plt.savefig("plot1.png")
      plt.close()
      frequency,power =LombScargle(time,flux).autopower()
      best_freq = frequency[np.argmax(power)]
      period = 1/best_freq
      print("detected periods (days)",period)
      plt.figure()
      plt.plot(1/frequency,power)
      plt.xlabel("periods(days)")
      plt.ylabel("power")
      plt.title("LombScargle Periodogram")
      plt.savefig("plot2.png")
      plt.close()
      phase = (time%period)/period
      plt.figure()
      plt.scatter(phase,flux,s=3)
      plt.xlabel("phase")
      plt.ylabel("phase- folded light curve")
      plt.savefig("plot3.png")
      plt.close()
