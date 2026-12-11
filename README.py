# PANDAS.py
import pandas as pd
df=pd.read_excel("products.xl.xlsx")
print(df)
print(df.head(5))
print(df.tail(5))
print(df.describe())
print(df.loc[0:5])
print(df.iloc[1:4,3:5])
