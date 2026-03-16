import pandas as pd

def load_data(file_path):
    # Load the dataset
    df = pd.read_excel(file_path)
    print("Data loaded successfully.")
    print("Shape:", df.shape)
    
    return df

def explore_data(df):
    # Display basic information about the dataset
    print("Dataset Info:\n", df.info())
    print("\nMissing Values:\n", df.isnull().sum())
    print("\nSummary Statistics:\n", df.describe())
    print("\nColumn Names:\n", df.columns)

def clean_data(df):

    # Remove duplicates
    df = df.drop_duplicates()

    # Drop rows with missing values
    df = df.dropna(subset=['CustomerID'])
    df['CustomerID'] = df['CustomerID'].astype(int)
    
    # Convert InvoiceDate to datetime
    if 'InvoiceDate' in df.columns:
        df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    
    # Handle outliers (example: remove rows where 'value' is greater than 100)
    if 'value' in df.columns:
        df = df[df['value'] <= 100]

    #Remove rows with negative or zero quantity
    if 'Quantity' in df.columns:
        df = df[df['Quantity'] > 0]

    #Remove rows with negative or zero price
    if 'UnitPrice' in df.columns:
        df = df[df['UnitPrice'] > 0]

    #Create a new column 'TotalPrice' by multiplying 'Quantity' and 'UnitPrice'
    if 'Quantity' in df.columns and 'UnitPrice' in df.columns:
        df['TotalPrice'] = df['Quantity'] * df['UnitPrice']

    print("Data cleaned successfully.")
    print("Shape after cleaning:", df.shape)
        
    return df

def save_cleaned_data(df, file_path):
    #Save the Cleaned dataset to a new excel file
    df.to_csv(file_path, index=False)


def main():

    # Path to the raw dataset
    input_file = 'data/Online Retail.xlsx' 
    output_file = 'outputs/Online_Retail_Cleaned.csv'

    #Load the data
    df = load_data(input_file)
    
    #Explore the data
    explore_data(df)

    #Clean the data
    cleaned_df = clean_data(df)

    #Save the cleaned data
    save_cleaned_data(cleaned_df, output_file)

if __name__ == "__main__":
    main()


