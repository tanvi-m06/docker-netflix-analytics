import pandas as pd

df= pd.read_csv("data/netflix_titles.csv")
df["country"]=df["country"].fillna("Unknown")
df.drop_duplicates(inplace=True)
df["country"] = df["country"].str.strip()
print("Dataset cleaned")