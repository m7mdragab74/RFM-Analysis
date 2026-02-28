import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#load data
df = pd.read_csv("online_retail_II.csv")

#data exploration
df.head()
df.info()
df.isnull().sum()

#data cleaning 
df = df.dropna(subset=['Customer ID'])
df = df[~df['Invoice'].astype(str).str.startswith('C')]
df = df[df['Quantity'] > 0]
df = df[df['Price'] > 0]

#data transformation
df['TotalPrice'] = df['Quantity'] * df['Price']
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

#rfm analysis
reference_date = df['InvoiceDate'].max()

rfm = df.groupby('Customer ID').agg({
    'InvoiceDate': lambda x: (reference_date - x.max()).days,
    'Invoice': 'nunique',
    'TotalPrice': 'sum'
})

rfm.columns = ['Frequency', 'Recency', 'Monetary']

# Scoring with ranking

rfm['R_score'] = pd.qcut(
    rfm['Recency'].rank(method='first'),
    4,
    labels=[4,3,2,1]
)

rfm['F_score'] = pd.qcut(
    rfm['Frequency'].rank(method='first'),
    4,
    labels=[1,2,3,4]
)

rfm['M_score'] = pd.qcut(
    rfm['Monetary'].rank(method='first'),
    4,
    labels=[1,2,3,4]
)

#Segment Logic
def segment(row):

    if row['R_score'] == 4 and row['F_score'] == 4 and row['M_score'] == 4:
        return "Champions"

    elif row['R_score'] >= 3 and row['F_score'] >= 3 and row['M_score'] >= 3:
        return "Loyal Customers"

    elif row['R_score'] >= 3 and row['F_score'] <= 2:
        return "Potential Loyalists"

    elif row['R_score'] <= 2 and row['F_score'] >= 3:
        return "At Risk"

    elif row['M_score'] == 4:
        return "Big Spenders"

    else:
        return "Others"

rfm['Segment'] = rfm.apply(segment, axis=1)
print(rfm['Segment'].value_counts())
print("\nAverage RFM per Segment:")
print(rfm.groupby('Segment')[['Recency','Frequency','Monetary']].mean())

segment_revenue = rfm.groupby('Segment')['Monetary'].sum()
segment_revenue_ratio = segment_revenue / segment_revenue.sum() * 100
print(segment_revenue_ratio)

#RFM Score
rfm['RFM_Score_Total'] = (
    rfm['R_score'].astype(int) +
    rfm['F_score'].astype(int) +
    rfm['M_score'].astype(int)
)
print(rfm.sort_values('RFM_Score_Total', ascending=False).head(10))

#data visualization
#Distribution of Segments
plt.figure(figsize=(10,6))
sns.countplot(data=rfm, x='Segment')
plt.xticks(rotation=45)
plt.title("Customer Segments Distribution")
plt.show()

#Average Monetary per Segment
rfm.groupby('Segment')['Monetary'].mean().plot(kind='bar')
plt.title("Average Spending per Segment")
plt.show()

#Heatmap RFM Scores
sns.heatmap(
    rfm.groupby('Segment')[['Recency','Frequency','Monetary']].mean(),
    annot=True,
    cmap='coolwarm'
)
plt.show()