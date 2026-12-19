import pandas as pd
csv_filepath = r/Users/tylerjeter/Documents/Astrophysics Research/Python stuff/SEIP_data.csv'
csv_dataframe = pd.read_csv(csv_filepath)
print(csv_dataframe.head())
print(csv_dataframe.info())

average_snr_i1 = csv_dataframe['i1_snr'].mean()
print("Average SNR for i1:", average_snr_i1)
average_snr_i2 = csv_dataframe['i2_snr'].mean()
print("Average SNR for i2:", average_snr_i2)
average_snr_i3 = csv_dataframe['i3_snr'].mean()
print("Average SNR for i3:", average_snr_i3)
average_snr_i4 = csv_dataframe['i4_snr'].mean()
print("Average SNR for i4:", average_snr_i4)