# level encoding to handle categorical data 
import pandas as pd

from sklearn.preprocessing import LabelEncoder

data = {
    'Fruit': [ 'Apple','Banana','Orange','Apple','Banana'],
    'Color':[ 'Red','Yellow','Orange','Green','yellow']
}

df = pd.DataFrame(data)
print("Original DataSet : \n",df)

label_encoder = LabelEncoder()
df_label_encoded = df.copy()
df_label_encoded['Fruit'] = label_encoder.fit_transform(df['Fruit'])
df_label_encoded['Color'] = label_encoder.fit_transform(df['Color'])

print("\n After Label Encoding : ")
print(df_label_encoded)
