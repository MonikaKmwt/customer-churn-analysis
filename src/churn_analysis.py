#ANALYZE CHURN BEHAVIOR

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def load_customer_data(file_path):

    df = pd.read_csv(file_path)
    print("Dataset loaded succeessfully.")
    print("Dataset shape:", df.shape)
    return df
    
def churn_rate_analysis(df):
    
    # Calculate and print the overall churn rate
    churn_rate = df['Churn'].mean()
    print("Overall Churn Rate:", round(churn_rate * 100, 2), "%")

def recency_distribution(df):

    # Visualize the distribution of customer recency (days since last purchase)
    plt.figure(figsize=(10, 6))
    sns.histplot(df['RecencyDays'], bins=30)
    plt.title('Customer Recency Distribution')
    plt.xlabel('Days Since Last Purchase')
    plt.ylabel('Number of Customers')
    plt.savefig("outputs/recency_distribution.png")
    plt.show()

def segment_profile(df):

    profile = df.groupby('Segment').agg({
        'PurchaseFrequency': 'mean',
        'TotalSpent': 'mean',
        'RecencyDays': 'mean',
        'Churn': 'mean',
        'CLV': 'mean'
    })
    print("\nSegment Profile:")
    print(profile)

def spending_vs_churn(df):

    # Analyze the relationship between total spending and churn
    plt.figure(figsize=(10, 6))
    sns.boxplot(x='Churn', y='TotalSpent', data=df)
    plt.title("Spending Behavior: Churn vs Active Customers")
    plt.savefig("outputs/spending_vs_churn.png")
    plt.show()

def Frequency_vs_churn(df):

    # Analyze the relationship between purchase frequency and churn
    plt.figure(figsize=(10, 6))
    sns.boxplot(x='Churn', y='PurchaseFrequency', data=df)
    plt.title("Purchase Frequency: Churn vs Active Customers")
    plt.savefig("outputs/frequency_vs_churn.png")
    plt.show()

def main():

    input_file = "outputs/customer_final_data.csv"

    df = load_customer_data(input_file)
    churn_rate_analysis(df)
    recency_distribution(df)
    segment_profile(df)
    spending_vs_churn(df)
    Frequency_vs_churn(df)

if __name__ == "__main__":
    main()