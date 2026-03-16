#RFM Analysis(RFM Model) is a customer segmentation technique used in marketing to analyze and categorize customers based on their purchasing behavior.
#RFM stands for Recency, Frequency, and Monetary value, which are the three key dimensions used to evaluate customer behavior.
#We will transform transaction data into customer-level behavior data.
#Recency - hoe recently the cuztomer made a purchase
#frequency - how often the customer makes a purchase
#monetory - how much the cutomer spends on average

import pandas as pd

def load_clean_data(file_path):

    #load the data
    df = pd.read_csv(file_path)
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    print("Data loaded successfully")
    print("Data shape:", df.shape)
    return df

def customer_features(df):

    #Create customer features
    customer_data = df.groupby('CustomerID').agg({
        'InvoiceDate' : ['min', 'max'],
        'InvoiceNo' : 'nunique',
        'TotalPrice' : 'sum'
        }).reset_index()

    customer_data.columns = [
        'CustomerID',
        'FirstPurchaseDate',
        'LastPurchaseDate',
        'PurchaseFrequency',
        'TotalSpent'
    ]

    #Calculate average order value
    customer_data['AvgOrderValue'] = (
    customer_data['TotalSpent'] / customer_data['PurchaseFrequency'])

    #Calculate average purchase interval
    customer_data['AvgPurchaseInterval'] = (
        (customer_data['LastPurchaseDate'] - customer_data['FirstPurchaseDate']).dt.days)/(customer_data['PurchaseFrequency'] - 1)
    #Handle cases where PurchaseFrequency is 1 to avoid division by zero
    customer_data['AvgPurchaseInterval'] = customer_data['AvgPurchaseInterval'].fillna(0)

    #Calculate customer lifetime value (CLV) by purchase timing
    customer_data['CLV'] = (
    customer_data['AvgOrderValue'] *
    customer_data['PurchaseFrequency'] /
    (customer_data['AvgPurchaseInterval'] + 1))

    print("Customer data created successfully")
    print("customer_data shape:", customer_data.shape)
    return customer_data

def calculate_recency(customer_data):

    #recency_days_calculation
    today = customer_data['LastPurchaseDate'].max()
    customer_data['RecencyDays']= (today - customer_data['LastPurchaseDate']).dt.days
    print("Recency days calculated successfully.")
    return customer_data

def label_churn(customer_data):

    #define churn label
    churn_threshold = 90
    customer_data['Churn'] = customer_data['RecencyDays'] > churn_threshold
    print("Churn label created successfully.")
    return customer_data

def save_customer_data(df, output_path):

    df.to_csv(output_path, index=False)
    print("\nCustomer churn dataset saved to {output_path}")

def main():

    file_path = "outputs/Online_Retail_Cleaned.csv"
    output_path = "outputs/customer_churn_data.csv"

    df = load_clean_data(file_path)
    customer_data = customer_features(df)
    customer_data = calculate_recency(customer_data)
    customer_data = label_churn(customer_data)
    save_customer_data(customer_data, output_path)

if __name__ =="__main__":
    main()
