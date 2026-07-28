import pandas as pd

df = pd.read_csv('customer_shopping_behavior.csv')
# print(df)

# df.info()
# df.describe(include='all')   # include all the statistics summary for all the columns in the dataset
# print(df.describe(include='all'))

# print(df.isnull().sum())  # check for missing values in the dataset

# to fill the 37 missing value in review rating column we use median on specific category columns

df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))
# print(df.isnull().sum())


# to snake case the columns names

df.columns = df.columns.str.strip().str.lower().str.replace(' ','_')
# RENAME
df = df.rename(columns = {'purchase_amount_(usd)': 'purchase_amount'})
# print(df.columns)

# creating a column

labels = ['Young Adult','Adult','Middle Aged','Senior']
df['age_group'] = pd.qcut(df['age'],q=4,labels = labels)
# print(df[['age','age_group']])

# creating column the frequency mapping with the numeric value

frequency_mapping = {
    'Every 3 Months':90,
    'Annually':365,
    'Quarterly':90,
    'Monthly':30,
    'Bi-Weekly':14,
    'Weekly':7,
    'Fortnightly':14
}
df['frequency_mapping'] = df['frequency_of_purchases'].map(frequency_mapping)
# print(df[['frequency_of_purchases','frequency_mapping']])

# print((df['discount_applied'] == df['promo_code_used']).all())  # check if the discount_applied and promo_code_used columns are same or not

# to drop the column
df = df.drop(columns = ['promo_code_used'])
# print(df.columns)

from sqlalchemy import create_engine
from urllib.parse import quote_plus

password = quote_plus("Gaurishankar@1234")

engine = create_engine(
    f"mysql+pymysql://root:{password}@localhost:3306/customer_behavior"
)

df.to_sql(
    "customer_shopping",
    con=engine,
    if_exists="replace",
    index=False
)

print("Data uploaded successfully!")


