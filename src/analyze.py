import pandas as pd
import numpy as np

print("======================\nNetflix Data Analyser Pipeline\n======================")
df= pd.read_csv("data/netflix_titles.csv")
print("\nDataset loaded successfully")
df["country"]=df["country"].fillna("Unknown")
df.drop_duplicates(inplace=True)
df["country"] = df["country"].str.strip()
print("Dataset cleaned successfully\n")

#content summary
content_summary= df["type"].value_counts()
content_summary.to_csv("output/content_summary.csv")
#print("Content summary analysis completed")
print("-----------------------")
print("Content Type Distribution")
print("-------------------------")
print(content_summary)

#country summary
country10= df["country"].value_counts().head(10)
country10.to_csv("output/country_summary.csv")
#print("Country summary analysis completed")
print("\n-----------------------")
print("Top 10 Country")
print("-------------------------")
print(country10)

df["date_added"] = df["date_added"].str.strip()
pd.to_datetime(df["date_added"])
# Step 1: Convert to datetime
df["date_added"] = pd.to_datetime(df["date_added"],errors="coerce")

# Step 2: Extract year
df["year_added"] = df["date_added"].dt.year

# Step 3: Count per year
yearly_content = df["year_added"].value_counts().sort_index()

# Step 4: Save output
yearly_content.to_csv("output/yearly_content_summary.csv")

print("Yearly content analysis completed")

#avg releases per year
average_year=np.mean(df["release_year"])
newest_year= np.max(df["release_year"])
oldest_year= np.min(df["release_year"])

print("\n-----------------------")
print("Release Year Statistics")
print("-----------------------\n")
print(f"Average Release Year: {average_year:.2f}")
print(f"Oldest Content: {oldest_year}")
print(f"Newest Content: {newest_year}")

release_year_stats = pd.DataFrame({
    "Average Release Year": [average_year],
    "Oldest Content": [oldest_year],
    "Newest Content": [newest_year]
})

release_year_stats.to_csv(
    "output/release_year_statistics.csv",
    index=False
)
