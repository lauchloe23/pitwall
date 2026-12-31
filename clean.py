import pandas as pd

df = pd.read_csv('laps.csv')
print(len(df))

df = df[(df['LapNumber'] > 1) & (df['PitInTime'].isna()) & (df['PitOutTime'].isna()) & (df['TrackStatus'] == 1) & (df['Rainfall'] == 0)]
print(len(df))

print(df['TrackStatus'].value_counts())
print(df['Rainfall'].value_counts())

df.to_csv('clean.csv', index=False)
