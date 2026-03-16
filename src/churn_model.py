#

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

def load_dataset(file_path):

    df = pd.read_csv(file_path)
    print("Dataset loaded successfully.")
    print("Dataset shape:", df.shape)
    print(df['Churn'].value_counts())
    return df

def prepare_features(df):

    #convert churn to numeric
    df['Churn'] = df['Churn'].astype(int)
    features = df[['PurchaseFrequency', 'TotalSpent', 'AvgPurchaseInterval', 'AvgOrderValue', 'CLV']]
    target = df['Churn']
    return features, target

def split_data(X, y):

    # Split the data into training and testing sets
    print("Splitting data into training and testing sets...")
    X_train, X_test, y_train, y_test = train_test_split(X, y,
    test_size=0.2,
    random_state=42
    )
    return X_train, X_test, y_train, y_test

def train_logistic_regression(X_train, y_train):

    # Train a Logistic Regression model
    print("Training Logistic Regression...")
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)
    return model

def train_random_forest(X_train, y_train):

    # Train a Random Forest Classifier
    print("Training Random Forest Classifier...")
    model = RandomForestClassifier(n_estimators=100,
    random_state=42)
    model.fit(X_train, y_train)
    return model

def evaluate_model(model, X_test, y_test):

    # Evaluate the model's performance on the test set
    print("Evaluating model performance..")
    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    print("Accuracy:", accuracy)
    print("Classification Report:") 
    print(classification_report(y_test, predictions))

def main():

    input_path = "outputs/customer_final_data.csv"
    df = load_dataset(input_path)

    X, y = prepare_features(df)
    X_train, X_test, y_train, y_test = split_data(X, y)

    #Logistic Regression
    Linear_model = train_logistic_regression(X_train, y_train)
    print("\nLogistic Regression Performance:")
    evaluate_model(Linear_model, X_test, y_test)

    #Random Forest Classifier
    Random_forest_model = train_random_forest(X_train, y_train)
    print("\nRandom Forest Classifier Performance:")
    evaluate_model(Random_forest_model, X_test, y_test)

if __name__ == "__main__":
    main()

