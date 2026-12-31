import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv('clean.csv')
df = df[df['race'] == 'Spanish Grand Prix']

print(len(df))

for size in df["Compound"].unique():
    part = df[df["Compound"] == size]
    plt.scatter(part["TyreLife"], part["LapTimeSeconds"], label=size, s=5)

plt.legend()
plt.xlabel("Tyre Life (laps)")
plt.ylabel("Lap Time (seconds)")
plt.savefig("plot.png")