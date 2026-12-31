import pandas as pd
import tif1

races = ["Bahrain Grand Prix", "Portuguese Grand Prix", "Spanish Grand Prix", "Monaco Grand Prix", "Azerbaijan Grand Prix", "French Grand Prix", "Austrian Grand Prix", "British Grand Prix", "Dutch Grand Prix", "Italian Grand Prix", "United States Grand Prix", "Mexico City Grand Prix", "São Paulo Grand Prix", "Qatar Grand Prix", "Saudi Arabian Grand Prix", "Abu Dhabi Grand Prix"]
tables = []

for race in races:
    session = tif1.get_session(2021, race, "Race")
    laps = session.laps
    laps['race'] = race
    tables.append(laps)

data = pd.concat(tables)
data.to_csv('laps.csv', index=False)
print(len(data))

print(data.race.value_counts())