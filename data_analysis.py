import pandas as pd
import numpy as np
import plotly.express as px


df = pd.read_csv(r"C:\Users\svmor\Downloads\country_wise_latest.csv")


print(df.head())
print(df.info())
print(df.describe())
print(df.shape)


df.isnull().sum()  
df.fillna(0, inplace=True)  


df.columns = df.columns.str.lower().str.strip()


df.drop(columns=['new recovered'], errors='ignore', inplace=True)


df.rename(columns={'country/region': 'country', 'confirmed': 'confirmed'}, inplace=True)


print(df['confirmed'])  
print(df[['confirmed', 'country', 'deaths']])  
print(df[df['confirmed'] > 100000])  


print(df.sort_values(by='confirmed', ascending=False).head(10))


print(df.groupby('who region')[['confirmed', 'deaths', 'recovered']].sum())


df['death_rate'] = (df['deaths'] / df['confirmed']) * 100
df['recovery_rate'] = (df['recovered'] / df['confirmed']) * 100
df['weekly_increased_pct'] = (df['1 week change'] / df['confirmed last week']) * 100


print(df['confirmed'].max())
print(df['deaths'].sum())
print(df.nlargest(10, 'confirmed'))


print(df['who region'].value_counts())


df['log_confirmed'] = df['confirmed'].apply(np.log)
df['sqrt_confirmed'] = np.sqrt(df['confirmed'])


print(df)

top10 = df.nlargest(10, 'confirmed')
fig1 = px.bar(top10, x='country', y='confirmed', 
              title='Top 10 Countries by Confirmed COVID Cases',
              labels={'confirmed':'Confirmed Cases', 'country':'Country'})
fig1.show()

# 2️⃣ Scatter plot: Confirmed vs Deaths
fig2 = px.scatter(df, x='confirmed', y='deaths', hover_data=['country'],
                  title='Confirmed vs Deaths',
                  labels={'confirmed':'Confirmed Cases', 'deaths':'Deaths'})
fig2.show()


fig3 = px.histogram(df, x='confirmed', nbins=20, 
                    title='Distribution of Confirmed Cases',
                    labels={'confirmed':'Confirmed Cases'})
fig3.show()
