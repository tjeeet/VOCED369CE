import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams['figure.facecolor'] = 'lightgray'
plt.rcParams['axes.facecolor'] = 'lightgray'
plt.rcParams['legend.facecolor'] = 'white'

csv_filepath = r'/Users/tylerjeter/Documents/Astrophysics Research/Python stuff/SEIP_data.csv'
csv_dataframe = pd.read_csv(csv_filepath)

RA_Data = csv_dataframe['ra']
DEC_Data = csv_dataframe['dec']
Teff = csv_dataframe['Teff']

OStars_Dec = DEC_Data[Teff > 31900]
OStars_RA = RA_Data[Teff > 31900]
BStars_Dec = DEC_Data[(Teff > 10400) & (Teff < 31900)]
BStars_RA = RA_Data[(Teff > 10400) & (Teff < 31900)]
AStars_Dec = DEC_Data[(Teff > 7400) & (Teff < 10400)]
AStars_RA = RA_Data[(Teff > 7400) & (Teff < 10400)]
FStars_Dec = DEC_Data[(Teff > 5990) & (Teff <  7400)]
FStars_RA = RA_Data[(Teff > 5990) & (Teff < 7400)]
GStars_Dec = DEC_Data[(Teff > 5380) & (Teff < 5990)]
GStars_RA = RA_Data[(Teff > 5380) & (Teff < 5990)]
KStars_Dec = DEC_Data[(Teff > 3930) & (Teff < 5380)]
KStars_RA = RA_Data[(Teff > 3930) & (Teff < 5380)]
MStars_Dec = DEC_Data[(Teff > 2350) & (Teff < 3930)]
MStars_RA = RA_Data[(Teff > 2350) & (Teff < 3930)]


plt.scatter(OStars_RA, OStars_Dec, s = 1.5, color = 'darkblue')
plt.scatter(BStars_RA, BStars_Dec, s = 1.5, color = 'blue')
plt.scatter(AStars_RA, AStars_Dec, s = 1.5, color = 'green')
plt.scatter(FStars_RA, FStars_Dec, s = 1.5, color = 'yellow')
plt.scatter(GStars_RA, GStars_Dec, s = 1.5, color = 'orange')
plt.scatter(KStars_RA, KStars_Dec, s = 1.5, color = 'red')
plt.scatter(MStars_RA, MStars_Dec, s = 1.5, color = 'firebrick')
plt.xlabel('Right Ascension')
plt.ylabel('Declination')
plt.title('Declination vs. Right Ascension')

legend = plt.legend(['O Stars', 'B Stars', 'A Stars', 'F Stars', 'G Stars', 'K Stars', 'M Stars'])

for handle in legend.legend_handles:
    handle.set_sizes([20])
plt.show()
