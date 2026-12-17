import pandas as pd
df=pd.read_csv("students.csv")
# print(df)
# print(df.shape)
# print(df.isna().sum())
# df=df.drop_duplicates()
# print(df)
# print(df.shape)

df["maths"]=df["maths"].fillna(df["maths"].mean())
df["science"]=df["science"].fillna(df["science"].mean())
print(df)
print(df.isna().sum())