
from great_tables.data import metro
import pandas as pd

#creating a csv file from the data frame
df = pd.DataFrame(metro)

df.to_csv("metro_paris.csv", index=False)

