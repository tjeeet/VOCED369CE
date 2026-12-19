import numpy as np
import matplotlib.pyplot as plt
from astropy.io import fits
from astropy.visualization import ZScaleInterval
import astropy.units as u
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
from astropy.nddata import Cutout2D

fits_file = '/Users/tylerjeter/Documents/Astrophysics_Research/Python_stuff/SPITZER_I1_22839808_0000_6_E8143254_maic.fits'

with fits.open(fits_file) as hdul:
    data = hdul[0].data
    header = hdul[0].header 
    wcs = WCS(header)

vmin, vmax = ZScaleInterval().get_limits(data)

plt.figure(figsize=(8, 8))
plt.imshow(data, cmap='gray', origin='lower', vmin=vmin, vmax=vmax)
plt.colorbar(label='Pixel Value')
plt.title('SPITZER I1 Image')
plt.xlabel('Pixel X')
plt.ylabel('Pixel Y')
plt.tight_layout()
plt.show()
sample_sky = wcs.pixel_to_world(100, 100)

star_coord = SkyCoord("01h24m12.12s -74d17m35.2s", frame="icrs")
x_star, y_star = wcs.world_to_pixel(star_coord)

cutout = Cutout2D(data, position=(x_star, y_star), size=(30, 30), wcs=wcs)

# 2. Plot the cropped image with WCS axes
fig = plt.figure(figsize=(6, 6))
ax = fig.add_subplot(111, projection=cutout.wcs)

# Use ZScaleInterval so faint star flux stands out clearly against the background
vmin, vmax = ZScaleInterval().get_limits(cutout.data)
im = ax.imshow(cutout.data, origin="lower", cmap="viridis", vmin=vmin, vmax=vmax)

# Mark the center of the cutout (pixel 15, 15 in the 30x30 grid) to verify alignment
cx, cy = cutout.to_cutout_position((x_star, y_star))
ax.plot(cx, cy, marker="+", color="red", markersize=12, label="SSTSL2 J012412.12-741735.2")

ax.set_xlabel("Right Ascension (J2000)")
ax.set_ylabel("Declination (J2000)")
ax.set_title("30x30 Pixel Cutout: SSTSL2 J012412.12-741735.2")
ax.legend(loc="upper right")
plt.colorbar(im, ax=ax, label="Flux (MJy/sr)")
plt.tight_layout()
plt.show()

print(f'Sample sky coordinates at pixel (100, 100): RA = {sample_sky.ra}, Dec = {sample_sky.dec}')
