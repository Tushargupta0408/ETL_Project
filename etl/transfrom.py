import pandas as pd

class Transform:
    def Transformer(self, data):

        df = pd.DataFrame(data)

        df['City'] = df['address'].apply(lambda x: x['city'])
        df['Company'] = df['company'].apply(lambda x: x['name'])
        df['Tag Line'] = df['company'].apply(lambda x: x['catchPhrase'])

        df.drop('company', axis=1, inplace=True)

        df['email'] = df['email'].str.lower()

        return df
