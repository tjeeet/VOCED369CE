import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('SEIP_data.csv')

cols_to_plot = ['Teff', 'logg', 'mips_obstype']

mask = ((df['mips_obstype'] == 0)&
        (df['Teff'] > 3930) & (df['Teff'] < 5380 ) & (df['logg'] > 3.8))

rowcount = int(mask.sum())

print(f'The number of main sequence stars in the dataset is: {rowcount}')
my_bins = [3900, 4000, 4100, 4200, 4300, 4400, 4500, 4600, 4700, 4800, 4900, 5000, 5100, 5200, 5300] # Create bins from 3500K to 5000K with a width of 100K
plt.hist(df.loc[mask, 'Teff'], bins=my_bins, color='red',edgecolor='black',linewidth=0.5, alpha=0.7)
plt.title('Histogram of K Stars')   
plt.xlabel('Effective Temperature (K)')
plt.ylabel('# of Stars')
plt.grid(axis='both', alpha=0.75) # Add gridlines to the y-axis for better readability
plt.ylim(0, 250) # Set y-axis limit to better visualize the distribution of temperatures
plt.legend(labels=[f'{rowcount} K Stars: 3930 K < T < 5380 K'], loc='upper right')
plt.show()