

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

def load_customer_data(file_path):
    df = pd.read_csv(file_path)
    print("Customer data loaded successfully.")
    print("Customer data shape:", df.shape)
    return df

def prepare_features(df):

    features = df[['PurchaseFrequency', 'TotalSpent', 'RecencyDays']]
    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(features)
    return scaled_features

def perform_clustering(features):

    print("Performing K-Means clustering...")
    kmeans = KMeans(n_clusters=4, random_state=42)
    clusters = kmeans.fit_predict(features)
    print("Clustering completed successfully.")
    return clusters

def visualize_segments(df):

    print("Visualizing customer segments...")
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x='PurchaseFrequency', y='TotalSpent', hue='SegmentName', palette='Set2')
    plt.title('Customer Segments')
    plt.xlabel('PurchaseFrequency')
    plt.ylabel('Total Spent')
    plt.legend(title='Segment')
    plt.savefig('outputs/customer_segments.png')
    plt.show()

def main():

    input_path = "outputs/customer_churn_data.csv"
    df = load_customer_data(input_path)
    scaled_features = prepare_features(df)
    df['Segment'] = perform_clustering(scaled_features)
    segment_names = {
        0: 'At Risk Customers',
        1: 'Lost Customers',
        2: 'Loyal/VIP Customers',
        3: 'High Value/Loyal Customers'
    }
    df['SegmentName'] = df['Segment'].map(segment_names)
    
    visualize_segments(df)

    df.to_csv('outputs/customer_final_data.csv', index=False)
    print("Customer segmentation completed.")

if __name__ == "__main__":
    main()