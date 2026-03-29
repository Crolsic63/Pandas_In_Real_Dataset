import pandas as pd

df = pd.read_csv('https://raw.githubusercontent.com/jorisvandenbossche/pandas-tutorial/master/data/titanic.csv')

print(type(df))
print(df)

df2 = pd.DataFrame.from_dict({'a': [1,2], 'b':[3,4], 'c':[5,6]})
print(df2)

df.to_csv('titanic.csv')
df.info()
print(df.shape)
print(df.columns)
print(df.head(5))
print(df.tail(5))
print(df.dtypes)

print(df['Name'])
print (df['Name'].shape)
print(df[['Name', 'Age']].head(3))

print(df.loc[[20,25], ['Name', 'Age']])

print(df[df["Age"] > 18])

print(df[df["Age"].isin([10,15,25])])

print(df[(df['Age'] == 25) | (df['Age'] == 30)])

print(df['Age'].isna().sum()) # люди у которых не указан возраст

print(df.sort_values('Age').head(5))

print(df.count())

print(df['Age'].mean())
print(df['Age'].median())
print(df['Age'].describe())

print(df.groupby('Sex')['Sex'].count())

(df["Age"].plot(kind="hist"))
