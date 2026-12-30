import tif1

session = tif1.get_session(2021, "Abu Dhabi Grand Prix", "Race")

laps = session.laps
print(laps.head())
print(len(laps))
print(laps.columns.tolist())