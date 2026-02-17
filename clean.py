import pandas as pd

df = pd.read_csv("netflix_raw_dataset.csv")
print(df.head())

print(df.info())
print(df.isnull().sum())

df = df.drop_duplicates()

df.columns = df.columns.str.lower().str.replace(" ", "_")

df['type'] = df['type'].str.lower().str.strip()
df['type'] = df['type'].replace({
    'tv show': 'TV Show',
    'movie': 'Movie'
})


df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')

print(df.isnull().sum())

print(df.info())
print(df.head())


df.to_csv("netflix_cleaned.csv", index=False)
