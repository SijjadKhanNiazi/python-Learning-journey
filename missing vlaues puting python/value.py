import pandas as pd
df = pd.read_csv("house.csv")
print("Missing values:\n", df.isnull().sum())
for column in df.select_dtypes(include='number').columns:
    df[column] = df[column].fillna(df[column].mean())
for column in df.select_dtypes(include='object').columns:
    df[column] = df[column].fillna(df[column].mode()[0])
df.to_csv("cleaned_data.csv", index=False)
